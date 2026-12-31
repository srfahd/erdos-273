"""Verify the reduction to 112 cases, physical counts, coefficients and bands."""
from collections import Counter
from functools import cache
from itertools import product
from math import gcd
if not __debug__:raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from restore112DV import audit as previous
from thirdX import audit as right
from octQ0 import audit as octets
m=check.m
stats=Counter()


def placements():
    seen=set()
    for d,h,y,j,e in product("BC",range(2),range(3),range(9),range(3)):
        u=int(d=="C")
        # Carry 198, 396 and 378 together through the exchange of thirds.
        if d=="B" and (e==2 or e==0 and y==2):
            def perm(r):return (3-r%3)%3+3*(r//3)
            y,j,e=map(perm,(y,j,e))
            assert perm(0)==0 and {perm(v) for v in range(9)}==set(range(9))
        # Permute the ninths of the third of 378 while fixing the ninth of 270.
        v=j%3 if j==u or j%3!=u else u+3
        assert j%3==v%3 and (j==u)==(v==u)
        tag=f"0{d}L9{y}{v}{e}{h}"
        seen.add(tag)
        stats["placements"]+=1
    assert seen==set(check.cases)


@cache
def counts(z,t,j,tag):
    a,b,c,s,omit,stage=previous.first.counts(z,t,j,tag[:4])
    assert not stage and not s
    y,ninth,e,h=map(int,tag[4:])
    x=next(v for v in range(2*t,864,32) if v%27==3*j+z)
    b+=int((x-1-3*ninth)%27==0)
    c+=int((x-1-3*y)%9==0)+int(x%4==2*h and (x-1-3*e)%9==0)
    result=a-8,b,c,omit
    assert check.position(z,t,j,0,check.code_for(tag)[14:])==(a-8,b,c,0,omit,True)
    return result


@cache
def compare(z,l,u,caps,tag):
    code=check.code_for(tag)
    octets.counts=lambda z,t,j,slot:counts(z,t,j,tag)
    cells=octets.compare(z,l,u,caps,code)
    if z==1:
        lo,hi=check.t.envelope(z,l,u,caps,code)[0]
        d=caps[0]
        def discount(a):return max(check.Q(),check.Q(a+8-d,1000-d))
        row=int(tag[1]=="C")
        for a in range(l,5):
            vals=[]
            for j in range(9):
                columns=sorted(discount(counts(1,k,j,tag)[0])
                               for k in range(u,16,2**(l-1)))
                group=[v for i,v in enumerate(columns) if min(4,5-i.bit_length())==a]
                vals.append(sum(group)/len(group))
            assert all(v==lo[a-1] for j,v in enumerate(vals) if j!=row)
            assert vals[row]==lo[a-1]+6*(hi[a-1]-lo[a-1])>=lo[a-1]
    return cells


def run():
    placements()
    check.install()
    octets.check=check.t
    octets.geometry=previous.previous.geometry
    octets.direct=right.direct
    # right.direct checks the independent expressions against its check.cell.
    # The previous comparison on the left has a different interface.
    from types import SimpleNamespace
    right.check=SimpleNamespace(cell=lambda z,caps,a,b,c,o:check.cell(z,caps,a,b,c,0,o,True))
    expected=[]
    for tag,cert in check.weights():
        code=check.code_for(tag)
        old=m.m.code_for(tag[:4])
        for n in set(check.core.mixed)|set(check.core.domain(check.cut)[0][1]):
            for x in range(gcd(n,144)):
                ok=m.allowed(n,x,old,None,m.cut)
                if n in (432,576,1152):ok=ok and x%2==1
                if n==396:ok=ok and x%12==4+6*int(tag[-1])
                assert ok==check.allowed(n,x,code,None,check.cut)
                stats["addresses"]+=1
        keys=[key for key,w in cert if key[0]=="p"]
        expected.append((tag,len(keys)))
        for key in keys:
            _,z,l,u,d,e,f,order=key
            stats["cells"]+=compare(z,l,u,(d,e,f),tag)
    print("cases",len(expected),"tests",sum(n for _,n in expected))
    for k,n in sorted(stats.items()):print(k,n)
    for mode in ("fast","signed"):
        rows=[s.split() for s in (check.here/(mode+".txt")).read_text().splitlines()[1:]]
        assert expected==[(k,int(n)) for k,n,*_ in rows]
        assert all(int(b)+int(c)==int(v)>0 for k,n,b,c,v in rows)
        print(mode,min((int(v),k) for k,n,b,c,v in rows))
    print("PASS")


if __name__=="__main__":run()
