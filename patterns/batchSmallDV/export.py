"""Reprice three integer lists on each of the twelve remaining geometries."""
from math import gcd
from pathlib import Path
import gzip
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from markSmall60V import check as m
from same112DV import check as first
from grouped40V.check import ordinary
from functools import cache
from batch111 import screen

# Display each transformed address modulo the indicated divisor.
axes={180:12,198:6,240:24,280:8,336:16,396:12,
      400:8,420:12,448:8,462:6,600:6,630:6}
scale=10**13


def allowed(n,r,code,u,c):
    if not m.allowed(n,r,code,u,c):return False
    if n in first.support():
        d,S=first.support()[n]
        if r%d not in S:return False
    return n!=336 or r%16!=2*code[-4]


def position(z,t,j,k,params):
    q,i=params[0]
    a,b,c,s,omit,large=m.position(z,t,j,k,params[1:])
    assert not large
    return a,b+int(z and t%8==i),c,s,omit,large,int(t%4==q)


@cache
def cell(z,caps,a,b,c,s,omit,large,p):
    if not z and not p:return m.cell(z,caps,a,b,c,s,omit,large)
    assert a<=640 and not omit and b<=4 and c+z<=10
    assert not z or 7*(1000-caps[1])>=2000
    assert not s or (not z and a==600 and s==40)
    credit=m.cell(z,caps,a,b,c,s,omit,large)[3]
    return (*ordinary(z,caps,a,b,c,p,z)[:3],credit)


def row(code,source,cert,bounds,verify,collect=None):
    tests=[(k,v) for k,v in cert if k[0]=="p"]
    jobs={r:m.price(r) for r in {m.request(k,code,m.cut) for k,v in tests}}
    credit=sum(v*m.t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in tests)
    data={"source":source}
    def report(prices,w,gap):
        assert w==sum(v for k,v in tests)
        if collect is not None:collect(prices,w)
        data["base"]=int((gap+credit)*scale//w)
        gains=data["gain"]={}
        for n,d in axes.items():
            assert n in first.support() and gcd(n,144)%d==0
            projected=prices[n]
            # Reconstruct the charge at every original residue for this axis.
            direct=[0]*n
            for key,weight in (tests if verify else ()):
                _,z,l,u=key[:4]
                cost=weight*jobs[m.request(key,code,m.cut)][n]
                if not cost:continue
                a=gcd(2**l,n)
                b=gcd(3,n)
                for r in range((2*u if z<2 else 1)%a,n,a):
                    if (r-z)%b==0:direct[r]+=cost
            pool={}
            for r,val in enumerate(direct):
                if verify:assert val==projected[r%gcd(n,144)]
                else:val=projected[r%gcd(n,144)]
                if allowed(n,r,code,None,m.cut):
                    assert val>=0
                    pool[r%d]=max(pool.get(r%d,0),val)
            top=max(pool.values())
            gains[str(n)]={str(k):int((top-pool[k])*scale//(w*m.core.S)) for k in sorted(pool)}
    count,val=m.core.check(code,m.cut,None,cert,bounds,jobs,report=report)
    assert count==len(tests)
    assert (val+credit*10**15//sum(v for k,v in tests))//100<=data["base"]
    return data


def combine(tag,source,cert,bounds):
    code=m.code_for(tag)
    joint={}
    start=None
    for q in (0,2):
        for i in range(0,8,2):
            if i==code[-4]:continue
            local=(*code[:14],(q,i),*code[14:])
            data=row(local,source,cert,bounds,start is None)
            if start is None:start=data["gain"]
            assert data["gain"]==start
            joint[str(q)+str(i)]=data["base"]+start["280"][str(2*q)]+start["336"][str(2*i)]
    low=min(joint.values())
    values={k:v for k,v in start.items() if k not in ("280","336")}
    values["quarter280-eighth336"]={k:v-low for k,v in joint.items()}
    return dict(source=source,base=low,gain=values)


@cache
def setup():
    note,update=map(Path,sys.argv[1:3])
    m.core.tables(note)
    bounds=m.core.revised(note,update)
    m.install()
    m.core.allowed=allowed
    m.six.positions=position
    m.six.cell=cell
    original=dict(m.weights())
    with gzip.open(here/"more.gz") as stream:other=json.load(stream)
    return bounds,original,other


def process(tag):
    bounds,original,other=setup()
    key=tag.replace("C","B")
    inputs=(("placements",original[tag]),("p",other["p"][key]),("q",other["q"][key]))
    result=[combine(tag,source,cert,bounds) for source,cert in inputs]
    exact=screen.matrix(result)
    small=list(screen.narrow(exact))
    assert list(screen.bitsets(exact))==list(screen.bitsets(small))
    print(tag,[r["base"] for r in result],file=sys.stderr,flush=True)
    return tag,result


def run():
    from concurrent.futures import ProcessPoolExecutor
    from multiprocessing import get_context
    assert len(sys.argv) in (4,5) and sys.argv[3] in ("--signed","--fast")
    workers=int(sys.argv[4]) if len(sys.argv)==5 else 1
    assert 1<=workers<=len(first.tags)
    if workers==1:
        out=dict(map(process,first.tags))
    else:
        with ProcessPoolExecutor(workers,mp_context=get_context("spawn")) as pool:
            out=dict(pool.map(process,first.tags))
    print(json.dumps(out,indent=1))


if __name__=="__main__":
    run()
