"""Audit the combined lift400W and end400W normalizations at all binary addresses."""
from collections import Counter
from functools import cache
from itertools import product
if not __debug__:raise RuntimeError('Assertions required')
if __package__:
    from . import check
else:
    import check
from lift400W import check as base


@cache
def permutation(mask,swap2,swap1):
    image=tuple(x^(mask if x%4==3 else 4 if x%4==2 and swap2 or x%4==1 and swap1 else 0)
                for x in range(16))
    assert image[0]==0 and all(image[x]%4==x%4 for x in range(16))
    for a,b,n in product(range(16),range(16),(1,2,4,8,16)):
        assert ((a-b)%n==0)==((image[a]-image[b])%n==0)
    return image


def run():
    tables=set()
    for part in (base,check):
        assert len(set(part.tags))==len(part.tags) and not tables.intersection(part.tags)
        tables.update(part.tags)
        for mode in ("fast","signed"):
            records=(part.here/(mode+".txt")).read_text().splitlines()[1:]
            assert [r.split()[0] for r in records]==list(part.tags)
            for record in records:
                n,*terms,total=map(int,record.split()[1:])
                assert n>0 and sum(terms)==total>0
    hits=Counter()
    for x,e,i,r,d in product(range(32),(3,7),range(0,8,2),range(16),"GJ"):
        inside=x%8==6
        mask=(x//2)^3 if inside else e^3
        f=8 if r%2 else r//2
        p=permutation(mask,i==6 or (i==4 and f==6),f==5)
        k,h=p[i]%8,p[e]%8
        w=8 if f==8 else p[f]%8
        if not inside:
            assert h==3
            tag=f"o{k}3"
        else:
            assert p[x//2]==3
            tail="9" if not k else "1"+d if w==1 else str(w)
            tag=f"i{k}{h}{tail}"
        assert tag in tables
        hits[tag]+=1
        code=check.code_for(tag)
        a240=next(a for a in range(0,48,6) if a%16==2*h)
        a336=next(a for a in range(4,48,6) if a%16==2*k)
        a352=x%16 if x%2 else 2*p[x//2]%16
        a400=r if r%2 else 2*w
        for n,a in ((88,6),(112,0),(240,a240),(336,a336),(352,a352),(400,a400)):
            assert check.allowed(n,a,code,None,check.cut)
    assert set(hits)==tables
    for part in (base,check):
        print(part.here.name,len(part.tags),sum(hits[t] for t in part.tags))
        print(" ".join(f"{t}={hits[t]}" for t in part.tags))
    print("placements",sum(hits.values()),"cases",len(tables),"transports",permutation.cache_info().misses)
    print("PASS")


if __name__=="__main__":run()
