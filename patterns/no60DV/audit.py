"""Reconstruct the deleted singleton cells and compare to the D lists."""
from collections import Counter
from functools import cache
from itertools import product
from math import gcd
if not __debug__:raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from markSmall60V import audit as previous
from octQ0 import audit as octets
m=check.m

@cache
def counts(z,t,j,tag):
    a,b,c,s,omit=previous.counts(z,t,j,tag)
    # The binary and ternary residues of 270 and 60, projected to 864.
    x=next(n for n in range(2*t,864,32) if n%27==3*j+z)
    overlap=(x%gcd(864,270)==0 and (x-6)%gcd(864,60)==0)
    if overlap:
        assert omit and x%8 in (2,6)
        assert a+s==(1080 if x%8==2 else 880)
        a,s=a+s-200,200
    else:assert not s
    code=check.code_for(tag)
    entry=a,b,c,s,omit
    assert (*entry,False)==m.position(z,t,j,0,code[14:])
    return entry

def run():
    m.install()
    octets.geometry=previous.previous.geometry
    octets.check=m.t
    octets.direct=previous.direct
    cases={tag:n for tag,n in previous.placements().items() if tag[1]=="D"}
    assert set(cases)==set(dict(check.weights()))
    expected=[]
    stats=Counter()
    for tag,cert in check.weights():
        code=check.code_for(tag)
        orig=m.code_for(tag)
        assert code[:-2]==orig[:-2] and code[-1]==orig[-1]
        assert code[-2]==tag[0]+"6" and orig[-2]==tag[:2]
        stats["addresses"]+=previous.directions(orig)
        for n in set(m.core.mixed)|set(m.core.domain(m.cut)[0][1]):
            for x in range(gcd(n,144)):
                assert m.allowed(n,x,code,None,m.cut)==m.allowed(n,x,orig,None,m.cut)
        for z,t,j in product(range(2),range(16),range(9)):
            new=counts(z,t,j,tag)
            old=previous.counts(z,t,j,tag)
            assert (new!=old)==(z==0 and t%4==3 and j==0)
            if new!=old:
                assert new[0]==680 and old[0]==880 and new[3]==200 and old[3]==0
                stats["changed"]+=1
        octets.counts=lambda z,t,j,slot:counts(z,t,j,tag)
        keys=[key for key,v in cert if key[0]=="p"]
        expected.append((tag,len(keys)))
        for key in keys:
            _,z,l,h,d,e,f,order=key
            stats["cells"]+=octets.compare(z,l,h,(d,e,f),code)
            if z>=2:continue
            w,fixed,(zone,depths,job)=m.request(key,code,m.cut)
            assert zone==z
            if not z and l>=3 and h%4==1:
                assert w==80 and fixed==(10,30,40,60,100,150,270)
                assert m.request(key,code,m.cut)==m.request(key,orig,m.cut)
                assert m.factors(z,l,h,(d,e,f),code)==m.factors(z,l,h,(d,e,f),orig)
                stats["clips"]+=1
            else:assert not w and not fixed
            ts=range(h,8,2**(l-1))
            size=sum(not counts(z,t,0,tag)[-1] for t in ts)
            if not depths:
                assert not z and not size and order[-1]==70
            else:
                assert sum(min(len(ts),2**(4-j)) for j in depths)==size*len(depths)
                if size<len(ts):assert size==4 and depths==(2,) and (l,h)==(1,0)
            if z:assert size==len(ts)
    print("cases",len(expected),"tests",sum(n for _,n in expected))
    for k,n in sorted(stats.items()):print(k,n)
    for mode in ("fast","signed"):
        data=(check.here/(mode+".txt")).read_text().splitlines()[1:]
        rows=[line.split() for line in data]
        assert [(tag,int(n)) for tag,n,*_ in rows]==expected
        assert all(int(x)+int(y)==int(r)>0 for tag,n,x,y,r in rows)
        print(mode,min(int(row[-1]) for row in rows))
    print("PASS")
if __name__=="__main__":run()
