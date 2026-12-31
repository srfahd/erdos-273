"""Independent check of the placements and the 46 extra supports in the DK projection."""
from math import gcd
from itertools import product
from pathlib import Path
if not __debug__:raise RuntimeError('Assertions required')
if __package__:
    from . import export as e
else:
    import export as e

def rows(path):
    out={}
    for s in path.read_text().splitlines():
        p=s.split()
        if p[0].isdigit():
            n,d,*r=map(int,p)
            assert n not in out
            out[n]={x for x in range(144) if x%d in r}
    return out

def run():
    old=rows(e.source.here/'signed.txt')
    extra=rows(e.m.here/'signed.txt')
    assert len(old)==14 and len(extra)==46
    free={x for x in range(144) if x%6 in (0,4)}
    free.update((23,39,59,71,75,95,107,111,123,143))
    assert free==e.live
    tags=set()
    used=0
    for (q,i),h,s,o,r in product(((0,0),(0,2),(3,0)),range(2),range(4),(3,7),range(0,8,2)):
        if r==i:continue
        p=[x^4 if x%4==3 and o==7 else x for x in range(16)]
        S=p[4*s+q]
        b=[x^8 if x%8==S%8 and S>=8 else x for x in p]
        assert sorted(b)==list(range(16))
        assert all(b[x%d]%d==b[x]%d for x in range(16) for d in (1,2,4,8))
        assert b[o]%8==3 and b[i]%8==i and b[r]%8==r and b[4*s+q]<8
        assert all(x%8==y%8 for x,y in zip(p,b))
        tags.add(f"{q}XL{i}{h}{b[4*s+q]}{r}")
        used+=1
    assert tags==set(e.parents()) and len(tags)==36
    print('normalized',used,len(tags))
    tested=cells=0
    e.install()
    for tag in sorted(tags):
        q,i,h,s,r=map(int,tag[0]+tag[3:])
        code=e.code_for(tag)
        assert e.parent(tag)==tag[:5]+(str(s) if (q,i,h)==(3,0,1) else '9')
        binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),70:(2,0),
                88:(8,2*q),100:(4,2),112:(16,2*i),180:(4,0),240:(16,6),250:(2,0),
                280:(4,0),336:(16,2*r),352:(16,2*s),396:(4,2*h)}
        zones={n:{0} for n in (30,60,150,180,240)}
        zones.update({n:{4} for n in (42,66,126,198,210,330,336,378,396,462,810)})
        zones[270]={5}
        for n in set(e.core.mixed)|set(e.core.domain(e.cut)[0][1]):
            g=gcd(144,n)
            d,res=binary.get(n,(1,0))
            A=set(range(res,144,d)) & set(old.get(n,range(144)))
            if n in extra:A &= extra[n]&free
            if n in zones:A={x for x in A if x%6 in zones[n]}
            if n in (420,540):A={x for x in A if x%12 in ((0,4,10) if n==420 else (0,10,11))}
            expected={x%g for x in A}
            got={x for x in range(g) if e.allowed(n,x,code,None,e.cut)}
            assert got==expected and got,(tag,n,expected,got)
            tested+=g
        marks={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),60:(2,0),
               66:(0,1),88:(2*q,0),100:(2,0),112:(2*i,0),126:(0,1),150:(0,0),
               180:(0,0),198:(0,4),240:(6,0),250:(0,0),336:(2*r,1),352:(2*s,0),
               378:(0,1),396:(2*h,4)}
        for z,t,j in product(range(2),range(16),range(9)):
            live={n for n,(x,y) in marks.items() if (2*t-x)%gcd(32,n)==0 and (3*j+z-y)%gcd(27,n)==0}
            a=sum(1000//gcd(n,125) for n in live if n%5==0)
            b=sum(n%7==0 for n in live)
            c=sum(n%11==0 for n in live)
            assert e.position(z,t,j,0,code[14:])==(a-8,min(5,b),c,60 in live),(tag,z,t,j,live)
            cells+=1
    print("addresses",tested,"cells",cells)
    print("PASS")
if __name__=="__main__":run()
