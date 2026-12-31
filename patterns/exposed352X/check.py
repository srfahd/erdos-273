"""Private residues and simultaneous exposure modulo 15840."""
from collections import Counter
from fractions import Fraction as Q
from math import ceil, gcd, isqrt
from pathlib import Path
import sys
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from supportX60V import check as m

M=15840
J=(22,66,88,198,330,352,396,660,880,990,1320,3168,5280)
private=(198,396,660)
assert J==tuple(n for n in range(22,M+1,22) if M%n==0
                and all((n+1)%p for p in range(2,isqrt(n+1)+1)))
core,cut,t,request,price,code_for=m.core,m.cut,m.t,m.request,m.price,m.code_for


def position(z,t,j,k,params):
    a,b,c,s,omit,large,stage=m.position(z,t,j,k,params)
    assert c==1+z+int(t%4==int(params[-2][0])) and stage=="B"
    # Remove 22, 66, 88 and the mark of 330.
    return a,b,0,s,omit,large,"A"


def install():
    m.install()
    m.six.positions=position


def weights():
    for tag,cert in m.weights():
        out=[]
        for key,v in cert:
            if key[0]=="p":
                _,z,l,u,*rest=key
                last=int(z==0 and l>1 and u%2)
                order=[n for n in key[-1] if n not in J]
                if last:assert order[-1]==70
                i=len(order)-last
                key=[*key[:-1],order[:i]+list(J)+order[i:]]
            out.append((key,v))
        yield tag,out


def capacities(keys):
    """Use the whole compatible region for both small-region tests."""
    rates=Counter()
    for (_,z,l,u,d,e,f,order),v in keys:
        assert z in (0,1,3,5) and 1<=l<=4
        if z>=3:assert l==1 and (u==0 or (z,u)==(3,3))
        rate=Q(v*1000**2,(1000-d)*(1000-f))
        for x in core.grid(z,l,u):
            rates[x]+=rate
    return rates


def run(bounds,joint):
    assert set(J)<=set(core.mixed)
    stream=weights() if joint else m.weights()
    print("case tests gap cap all" if joint else "case tests gap cap 198 396 660")
    minima=[]
    for tag,cert in stream:
        code=code_for(tag)
        keys=[(k,v) for k,v in cert if k[0]=="p"]
        req={request(k,code,cut) for k,v in keys}
        jobs={r:price(r) for r in req}
        if joint:
            jobs={r:row|dict.fromkeys(J,0) for r,row in jobs.items()}
        assert all(t.envelope(z,l,u,(d,e,f),code)[3]==0
                   for (_,z,l,u,d,e,f,order),v in keys)
        cap=max(capacities(keys).values())
        def report(prices,w,gap):
            assert w==sum(v for k,v in keys)
            if joint:
                assert all(not any(prices[n].values()) for n in J)
                values=[gap]
            else:
                values=[]
                for n in private:
                    maximum=max(prices[n][r] for r in range(gcd(n,144))
                                if m.allowed(n,r,code,None,cut))
                    values.append(gap+Q(maximum,core.S))
            # The displayed gap and cap are rounded in opposite directions.
            counts=tuple(ceil(g*M/cap) for g in values)
            minima.append(counts)
            print(tag,len(keys),gap*10**15//w,ceil(cap*10**15/w),*counts,flush=True)
        core.check(code,cut,None,cert,bounds,jobs,report=report)
    assert len(minima)==8
    least=tuple(map(min,zip(*minima)))
    assert least==((141,) if joint else (12,10,6))
    if not joint:assert min(map(sum,minima))==29
    print("minimum",*least)
    print("PASS")


if __name__=="__main__":
    assert len(sys.argv)==5 and sys.argv[3] in ("--fast","--signed")
    assert sys.argv[4] in ("--joint","--private")
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    joint=sys.argv[4]=="--joint"
    (install if joint else m.install)()
    run(bounds,joint)
