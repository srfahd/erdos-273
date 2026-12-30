"""Independent reconstruction for the region 5 exclusion."""
import sys
from pathlib import Path
if not __debug__:raise RuntimeError("Enable assertions")
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from fifth180V import check
from row270.sieve import A,J,experiment,mixed
from itertools import product
from fractions import Fraction as Q
import json,gzip
check.core.tables(Path(sys.argv[1]))
check.install()
ct=check.core
assert sys.argv[-1]=='--signed'
scale=2**(A-8)*3**(J-5)
w=[]
for x,y in product(range(1,A+1),range(J+1)):
    lo,hi=(Q(256,2**(x+1)) if x<A else 0),Q(256,2**x)
    start,end=(Q(243,3**(y+1)) if y<J else 0),Q(243,3**y)
    def box(w,h):
        return max(0,min(w,hi)-lo)*max(0,min(h,end)-start)
    exp=scale*(2*box(32,27)+box(35,54)-box(32,54))/2
    if exp>0:
        assert int(exp)==exp
        w.append((int(exp),{m:t[2:] for m,t in mixed.items() if m not in (150,210) and m%2**(x+1) and m%3**(y+1)}))
assert sum(x for x,d in w)==35*27*scale
name=check.here/'weights.gz'
tags=tuple(json.load(gzip.open(name))[1])
certs=check.base.certificates(check.here,tags)
jobs={}
for tag in tags:
    for key,v in certs[tag]:
        if key[:4]!=['p',3,1,3]:continue
        req=check.request(key,check.code_for(tag),'555T')
        used,(absent,depths,(shape,caps,order,bands))=req
        assert set(absent)=={150,210} and set(order[-2:])==set(absent)
        assert not any(bands[0]+bands[1]) and used==(1,)
        jobs[req]=tag
print('weighted signed tests',len(jobs))
for i,req in enumerate(jobs):
    used,(absent,depths,(shape,caps,order,bands))=req
    direct=experiment(caps,5,0)(order[:-2],w)
    assert direct|{150:0,210:0}==check.price(req)
    print(i+1,jobs[req],len(direct))
print('PASS')
