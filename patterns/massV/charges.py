"""Cross-check every placement and price, and sample omissions along the original lists."""
from collections import Counter
from functools import cache
from itertools import product
from math import gcd
from pathlib import Path
import sys
import gzip
if not __debug__:
    raise RuntimeError("Enable assertions")
if __package__:
    from . import check as m
else:
    import check as m
assert sys.argv[3:]==["--signed"]
C=m.core
labels=tuple(sorted(C.mixed))
exempt={10,22,28,30,40,42,60,66,70,88,100}
free=tuple(n for n in labels if n not in exempt)
assert len(labels)==517 and len(free)==506 and list(free)==m.free
assert C.S==10**16
S=(112,180,280,336,400,420,630,700,1008,1050,1200,1800,2520,2800,4200,6300,12600)
assert m.special==S and set(S)<=set(free)
@cache
def physical_rows(z,l,u,g):
    return tuple(sorted({r%g for r in range(144) if (r%2,r%3)==(z//3,z%3) and r//2%2**(l-1)==u}))
@cache
def positions(g,n):
    if n in (150,210):
        assert g==6
        return (0,4)
    return tuple(range(g))
def read(p):
    head,*data=gzip.decompress(Path(p).read_bytes()).decode().splitlines()
    assert tuple(map(int,head.split()[4:]))==free
    rows={}
    for line in data:
        c,b,n,*v=line.split()
        assert len(v)==507 and (c,b) not in rows
        rows[c,b]=int(n),tuple(map(int,v))
    assert tuple(rows)==tuple(product(m.t.cuts,m.t.tags))
    return rows
weights=m.t.overrides()
C.tables(Path(sys.argv[1]))
bounds=C.revised(*map(Path,sys.argv[1:3]))
data=read(m.here/"signed.gz")
assert len(data)==280
counter=Counter()
for cut in m.t.cuts:
    certs=m.t.certs(cut,weights)
    for tag in m.t.tags:
        code=m.t.prev.code_for(tag)
        assert code==(1,0,1,1,0,0,0,*map(int,tag))
        tests=[(k,w) for k,w in certs[tag] if k[0]=='p']
        assert len(tests)==data[cut,tag][0]
        for n in free:
            g=gcd(n,144)
            assert tuple(r for r in range(g) if C.allowed(n,r,code,None,cut))==positions(g,n)
        prices={}
        weight=sum(w for k,w in tests)
        lookup={n:[0]*gcd(n,144) for n in free}
        for j,(k,w) in enumerate(tests):
            _,z,l,u,a,b,c,order=k
            req=m.request(k,code,cut)
            assert tuple(sorted(order))==labels
            assert req[2]==tuple(order) and req[1]==(a,b,c)
            assert req[0]==C.geometry(z,l,u,cut)[0] and set(C.geometry(z,l,u,cut)[1]).isdisjoint(free)
            assert req[3][0]==req[3][1] and min(req[3][0])>=0
            idx=order.index(180)
            counter['nonterminal']+=int(idx<516)
            counter['tests']+=1
            if req not in prices:
                prices[req]=C.task(req)
            price=prices[req]
            assert min(price.values())>=0 and set(price)==set(labels)
            for n in free:
                x=w*price[n]
                for r in physical_rows(z,l,u,len(lookup[n])):
                    lookup[n][r]+=x
            if j==0 and '--signed' in sys.argv and tag in ('000','111'):
                for absent in (set(free[::2]),set(S),set(free)):
                    full=req[2]
                    new=tuple(sorted(full,key=lambda n:n in absent))
                    revised=C.task((req[0],req[1],new,req[3]))
                    assert all(revised[n]<=price[n] for n in labels if n not in absent)
                    counter['sample sublists']+=1
        report=[]
        C.check(code,cut,None,certs[tag],bounds,prices,report=lambda *p:report.append(p))
        (rows,W,gap),=report
        assert W==weight and W>0
        assert all(lookup[n]==[rows[n][r] for r in range(len(lookup[n]))] for n in free)
        g=[max(lookup[n][r] for r in positions(len(lookup[n]),n)) for n in free]
        result=(gap*10**15//W,*(v//(W*10) for v in g))
        assert result==data[cut,tag][1]
        assert result[0]<=0
        counter['gains']+=len(g)
        counter['comparisons']+=1
    print(cut,*counter.items(),flush=True)
print('PASS')
