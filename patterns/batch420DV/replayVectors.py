"""Replay each fixed list at a common vector of 544 projected addresses.

These are assignments for the price comparison only. No residue-class
covering assertion is made. Neither cuts.json nor a search routine is used.
"""
from fractions import Fraction
from math import gcd
from pathlib import Path
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
if __package__:
    from . import export as model
else:
    import export as model
where=Path(__file__).resolve().parent
m=model.m


def local_code(tag,addresses):
    code=m.code_for(tag)
    assert code[-4]==int(tag[-1])
    for n,r in addresses.items():
        assert type(r) is int and 0<=r<gcd(n,144)
        assert model.base.allowed(n,r,code,None,m.cut)
        if n%6==0:assert r%6 in (0,3,4,5)
    # The mixed comparison at 126 and 270 only bills the region.
    # Require the finer projected thirds used by the physical counts.
    assert addresses[126]%9==1
    assert addresses[270]%9==dict(B=1,C=4,D=0,F=0)[tag[1]]
    assert addresses[112]%16==2*code[-4]
    q=(addresses[280]%8)//2
    i=(addresses[336]%16)//2
    r=addresses[420]%12
    h=addresses[462]%6
    assert addresses[280]%4==0 and q in (0,2)
    assert addresses[336]%12==4 and i in (0,2,4,6) and i!=code[-4]
    assert r in (0,4,10) and h in (0,4,5)
    return (*code[:14],(q,i,r,h),*code[14:])


def replay(local,addresses,cert,bounds):
    tests=[(k,v) for k,v in cert if k[0]=="p"]
    jobs={r:m.price(r) for r in {m.request(k,local,m.cut) for k,v in tests}}
    credit=sum(v*m.t.envelope(z,l,u,(d,e,f),local)[3]
               for (_,z,l,u,d,e,f,order),v in tests)
    assert isinstance(credit,(int,Fraction))
    checked=set()
    values=[]

    def fixed(n,r,code,u,c):
        assert code==local and c==m.cut and u is None
        if r!=addresses[n]:return False
        assert model.base.allowed(n,r,code,u,c)
        checked.add(n)
        return True

    def report(prices,w,gap):
        assert checked==prices.keys()==addresses.keys()
        assert w==sum(v for k,v in tests)>0
        assert isinstance(gap,(int,Fraction))
        # Decide the sign before rounding, then round towards +infinity.
        assert gap+credit<0
        ceiling=-((-(gap+credit)*10**13)//w)
        assert ceiling<0
        values.append(ceiling)

    previous=m.core.allowed
    try:
        m.core.allowed=fixed
        count,_=m.core.check(local,m.cut,None,cert,bounds,jobs,report=report)
    finally:
        m.core.allowed=previous
    assert count==len(tests) and len(values)==1
    return values[0]


def run():
    assert sys.argv[3:] in (["--signed"],["--fast"])
    bounds,original,extra=model.base.setup()
    m.six.positions=model.position
    m.six.cell=model.cell
    data=json.loads((where/"vectors.json").read_text())
    labels=sorted(set(m.core.mixed)|set(m.core.domain(m.cut)[0][1]))
    assert data["labels"]==labels and len(labels)==544
    tags=model.first.tags
    assert set(data["vectors"])==set(tags) and len(tags)==12
    print("case joint labels placements p q")
    for tag in tags:
        addresses=dict(zip(labels,data["vectors"][tag],strict=True))
        local=local_code(tag,addresses)
        key=tag.replace("C","B")
        certs=original[tag],extra["p"][key],extra["q"][key]
        results=[replay(local,addresses,cert,bounds) for cert in certs]
        q,i,r,h=local[14]
        print(tag,f"{q}{i}/{r}/{h}",len(labels),*results,flush=True)
    print("PASS")


if __name__=="__main__":
    run()
