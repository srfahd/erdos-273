"""Recompute the signed prices of the large tests using a literal integration."""
from pathlib import Path
from math import lcm
from collections import Counter
import sys
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path[:0]=[str(here),str(here.parent)]
import check as t
assert Path(t.__file__).resolve()==here/"check.py"
from group420 import bundle
from row270 import sieve as R


def setup(note):
    t.core.tables(Path(note))
    t.install()


def integrate(item):
    req,(tag,l,width)=item
    z,depths,(shape,caps,order,bands)=req
    row=Counter()
    union=depths==(99,)
    if union:order=tuple(n for n in order if n!=396)+(396,)
    coeff=lcm(*(x.denominator for line in bands for x in line))
    events=[]
    for a in range(l,R.A+1):
        lo=0 if a==R.A else 2**(R.A-a-1)
        hi=2**(R.A-a)
        ix=min(hi,max(lo,width*2**(R.A-4)))
        for b in range(1,R.J+1):
            h=1 if b==R.J else 2*3**(R.J-b-1)
            active={m:tup[2:] for m,tup in t.core.mixed.items() if tup[0]<=a and tup[1]<=b}
            plain={m:tup for m,tup in active.items() if m!=150}
            discount=bands[int(b==1)][min(a,4)-1]
            if union:
                assert width==2**(4-l) and z==1 and bands[0]==bands[1]
                # The column covers all rows at rank >= 2 and half of rank 1.
                active.pop(396,None)
                if b==1:
                    assert h%2==0
                    combined=active|{198:(0,0,1)}
                    strips=(((hi-lo)*h//2,combined),((hi-lo)*h//2,active))
                else:
                    assert 198 in active
                    strips=(((hi-lo)*h,active),)
            else:strips=(((ix-lo)*h,active),((hi-ix)*h,plain))
            for n,vals in strips:
                if not n:continue
                events.append((n*coeff,vals))
                if discount:events.append((-n*int(coeff*discount),{m:v for m,v in vals.items() if m%5}))
    assert sum(n for n,vals in events if n>0)*3*2**l==2**R.A*3**R.J*coeff
    if z and width:
        assert width==2**(4-l)
        raw=bundle.experiment(caps,(70,210))(order,events)
    else:
        raw=R.experiment(caps,5,0)(order,events)
    got=t.price(req)
    for m,num in raw.items():
        val=(num+coeff-1)//coeff
        diff=got[m]-val
        assert diff in range(1+int(len(depths)==2 or union)),(tag,l,width,m,val,got[m])
        row[z,diff]+=1
    return row

def run(jobs):
    setup(sys.argv[1])
    stats=Counter()
    counts=Counter()
    seen={}
    prices=Counter()
    for tag,cert in t.weights().items():
        code=t.code_for(tag)
        for k,v in cert:
            if k[0]!="p":continue
            assert type(v)==int and v>0
            _,z,l,u,d,e,f,perm=k
            if z>1:continue
            req=t.request(k,code,t.cut)
            _,depths,(shape,caps,order,bands)=req
            assert shape==((256>>l,)*81,5)
            assert tuple(perm)==order
            # In R0, retain the three quarters of 150.
            cols=range(u,8,2**(l-1))
            width=sum(z or i%4!=int(tag[-1]) for i in cols)
            stats[z,width]+=1
            counts[req]+=1
            prev=seen.setdefault(req,(tag,l,width))
            assert prev[1:]==(l,width)
    if jobs==1:
        rows=list(map(integrate,seen.items()))
    else:
        import multiprocessing as mp
        with mp.get_context("spawn").Pool(jobs,initializer=setup,initargs=(sys.argv[1],)) as pool:
            rows=pool.map(integrate,seen.items(),chunksize=1)
    assert len(rows)==len(seen)
    for req,row in zip(seen,rows):
        prices.update({k:v*counts[req] for k,v in row.items()})
    print(stats,prices,sum(prices.values()),len(seen))
    print("PASS")


if __name__=="__main__":
    jobs=1
    if len(sys.argv)==6:
        assert sys.argv[4]=="--jobs"
        jobs=int(sys.argv[5])
        del sys.argv[4:]
    assert sys.argv[3:]==["--signed"] and jobs>=1
    run(jobs)
