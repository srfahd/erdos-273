"""Re-integrate the 293 individual increments and verify every address minimum."""
from collections import Counter,defaultdict
from math import gcd
if not __debug__:raise RuntimeError('Assertions required')
if __package__:
    from . import check
else:
    import check
from end420KW.fees import direct,rotations,verify_types


def audit(keys,code):
    rows=defaultdict(Counter)
    count=Counter()
    for (_,z,l,u,d,e,f,order),weight in keys:
        if z>1:continue
        for t in range(u,16,2**(l-1)):
            for j in range(9):
                x=next(v for v in range(2*t,864,32) if v%27==z+3*j)
                a,b,c,s,mark,mode=check.position(z,t,j,0,code[14:])
                assert s==0 and mark==200*int(z!=0 or j!=0)
                count[z]+=1
                for typ,v in direct(z,a,b,c,d,e,f,mark).items():
                    rows[typ][x]+=weight*v
    costs=check.prior.fees(keys,code,check.allowed,check.position,check.omit)
    assert set(costs)==set(check.prior.labels)-set(check.omit)
    for n,vals in costs.items():
        p,cells=rotations(n)
        row=rows[check.core.mixed[n][2:]]
        assert set(vals)=={y for y in range(gcd(n,144)) if check.allowed(n,y,code,None,check.cut)}
        for y,gain in vals.items():
            assert gain*(p*check.prior.scale)==min(sum(row[x] for x in part) for part in cells[y])
    count["addresses"]=sum(map(len,costs.values()))
    return count


if __name__=="__main__":
    check.install()
    verify_types()
    assert set(check.omit)=={280,336,352} and 420 in check.prior.labels
    count=Counter()
    for tag,cert in check.weights().items():
        code=check.code_for(tag)
        keys=[(k,w) for k,w in cert if k[0]=="p"]
        count.update(audit(keys,code))
    print("cases",len(check.tags),"labels",len(check.prior.labels)-len(check.omit))
    print("cells in R0",count[0],"in R1",count[1])
    print("integrals",direct.cache_info().misses*len(check.prior.types),"address minima",count["addresses"])
    print("PASS")
