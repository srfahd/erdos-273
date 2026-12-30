"""Rebuild all projected price vectors at one common assignment per tag."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from math import gcd
from pathlib import Path
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from blendDV import export as model

base=model.base
m=model.m
core=m.core
scale=10**13


@cache
def compatible(z,l,u,g):
    # Each test fixes binary residue 2u on the large parity (1 on the
    # small parity), and ternary residue z mod 3 on either parity.
    r=2*u if z<2 else 1
    assert z<2 or (l,u)==(1,0) or (z,l,u)==(3,1,3)
    return tuple(i for i in range(g) if (i-r)%gcd(2**l,g)==0 and (i-z)%gcd(3,g)==0)


def replay(local,addresses,cert,bounds,counts,pure):
    tests=[(k,v) for k,v in cert if k[0]=="p"]
    jobs={r:m.price(r) for r in {m.request(k,local,m.cut) for k,v in tests}}
    credit=Q()
    direct={n:Counter() for n in addresses}
    for key,wt in tests:
        _,z,l,u,d,e,f,order=key
        credit+=wt*m.t.envelope(z,l,u,(d,e,f),local)[3]
        fees=core.geometry(z,l,u,m.cut)[1]
        mixed=jobs[m.request(key,local,m.cut)]
        assert fees.keys()==pure and mixed.keys()==core.mixed.keys()
        if z<2:discount=m.factors(z,l,u,(d,e,f),local)[2]
        for n in addresses:
            if n in pure:
                unit=fees[n]
                if z<2:
                    depth=max(j for j in range(1,5) if n%2**j==0)
                    unit*=discount[depth,n%9!=0]
            else:unit=mixed[n]
            if unit:
                cost=wt*unit
                for r in compatible(z,l,u,gcd(n,144)):
                    direct[n][r]+=cost
    values=[]
    def report(prices,w,gap):
        assert direct.keys()==prices.keys() and w==sum(v for k,v in tests)
        losses={}
        fixed=Q(gap)+credit
        for n,vector in direct.items():
            residues=range(gcd(n,144))
            assert all(vector[r]==prices[n][r] for r in residues)
            counts['pure' if n in pure else 'mixed']+=len(residues)
            pool={r:vector[r] for r in residues if base.allowed(n,r,local,None,m.cut)}
            assert min(pool.values())>=0 and addresses[n] in pool
            top=max(pool.values())
            fixed+=Q(top-pool[addresses[n]],core.S)
            if n in base.axes:continue
            # Explicitly admit absence with a zero price.
            pool[None]=0
            losses[n]={r:Q(top-v,w*core.S)*scale for r,v in pool.items()}
        assert len(losses)==532 and fixed<0
        values.append((losses,fixed*scale/w))
    core.check(local,m.cut,None,cert,bounds,jobs,report=report)
    assert len(values)==1
    return values[0]


def run(cuts,witnesses):
    assert sys.argv[3]=="--fast"
    bounds,original,extra=base.setup()
    m.six.positions=model.prior.position
    m.six.cell=model.prior.cell
    data=json.loads(witnesses.read_text())
    rows=json.loads(cuts.read_text())
    pure=set(core.domain(m.cut)[0][1])
    assert len(pure)==27 and set(core.mixed).isdisjoint(pure)
    assert set(base.axes)<=set(core.mixed) and len(core.mixed)==517
    labels=sorted(set(core.mixed)|pure)
    assert labels==data["labels"] and len(labels)==544
    assert set(rows)==set(data["vectors"])==set(model.prior.first.tags)
    counts=Counter()
    print("case joint blend-rows ceilings-of-three-fixed-margins")
    for tag in model.prior.first.tags:
        a=dict(zip(labels,data["vectors"][tag],strict=True))
        q,i,r,h=a[280]%8//2,a[336]%16//2,a[420]%12,a[462]%6
        code=m.code_for(tag)
        assert i!=code[-4] and a[126]%9==1
        assert a[270]%9==dict(B=1,C=4,D=0,F=0)[tag[1]]
        local=(*code[:14],(q,i,r,h),*code[14:])
        key=tag.replace("C","B")
        inputs=original[tag],extra["p"][key],extra["q"][key]
        results=[replay(local,a,cert,bounds,counts,pure) for cert in inputs]
        losses,margins=zip(*results)
        address=f"{q}{i}/{r}/{h}"
        def value(row):
            total=row["base"]
            for axis,options in row["gain"].items():
                label=address if axis==model.axis else str(a[int(axis)]%base.axes[int(axis)])
                total+=options[label]
            return total
        old=list(map(value,rows[tag][:3]))
        assert all(u<=v<0 for u,v in zip(old,margins))
        for row in rows[tag][3:]:
            w=list(map(int,row["source"]))
            assert len(w)==3 and all(u>=0 for u in w)
            exact=0
            for n,domain in losses[0].items():
                assert all(d[n].keys()==domain.keys() for d in losses)
                def rating(x):return sum(u*(d[n][x]//1) for u,d in zip(w,losses))
                all_values=[rating(x) for x in domain if x is not None]
                assert max(all_values)<=rating(None)
                exact+=min(all_values)
                counts["price minima"]+=1
            adjusted=sum(x*y for x,y in zip(old,w))+exact
            assert adjusted==value(row)<=sum(x*y for x,y in zip(margins,w))<0
        print(tag,address,len(rows[tag])-3,*(-((-v)//1) for v in margins),flush=True)
    print("checked",sorted(counts.items()))
    print("PASS")


if __name__=="__main__":
    run(Path(sys.argv[4]),Path(sys.argv[5]))
