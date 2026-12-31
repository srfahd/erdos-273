"""Exclude 240 by 42 for distinct digits of 70 and 210 in orientation 101."""
from pathlib import Path
from functools import cache
import gzip,json,sys
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from place240W import check as base
from avoid270W import check as prior
Q,t,prev,core,cut=base.Q,base.t,base.prev,base.core,base.cut
tags=("V9","J0","J2","J4")


def code_for(tag):
    assert tag in tags
    code=base.base.code_for('L30'+tag[-1])
    return (*code[:-2],tag[0],1,*code[-2:])


def allowed(m,r,code,u,c):
    if m==352:return r%16==6
    return base.allowed(m,r,code,u,c)


def position(z,t,j,k,params):
    a,b,c=base.position(z,t,j,k,params)
    d=params[-4]
    c+=int(t==3)
    return a,b,c,0,d=="V",z==j==0 and d=="J"


@cache
def cell(z,caps,a,b,c,s,fractional,omit):
    if not omit:return prior.cell(z,caps,a,b,c,s,fractional)
    assert not z and not s and not fractional
    assert a in (688,848,888)
    d,e,f=caps
    assert d<=448
    H=Q(min(a,800)-d,1000-d)
    B,C=(Q(max(0,1000*n-p*k),p*(1000-k)) for n,p,k in ((b,7,e),(c,11,f)))
    alpha=[1-Q(1000,p*(1000-k)) for p,k in zip((5,7,11),caps)]
    assert min(alpha)>0
    high=tuple(core.prod(1 if i else 1-width/v for i,width,v in zip(bits,(H,B,C),alpha))
               for bits in t.prev.bits3)
    pure=(1-H)*(1-B)*(1-C)
    assert 0<=pure<=1 and all(0<=v<=1 for v in high)
    return H,high,pure,Q()


def request(key,code,cut):
    return code[-4] if key[1]==0 else "-",prev.request(key,code,cut)


@cache
def price(req):
    typ,arg=req
    if typ!="J":return prior.lift.price((int(typ=="V"),arg))
    z,(job,flag,delta),extra=arg
    assert z==0 and not flag and not delta and extra is None
    old=core.mixed[70]
    assert old==(1,0,1,1,0)
    try:
        core.mixed[70]=(1,1,1,1,0)
        long=core.task(job)
        core.mixed[70]=(1,2,1,1,0)
        short=core.task(job)
    finally:
        core.mixed[70]=old
    return {m:(5*long[m]+short[m]+5)//6 for m in long}


def install():
    base.install()
    core.allowed=allowed
    t.prev.positions=position
    t.prev.cell=cell
    core.request=request


def weights():
    with gzip.open(here/'weights.gz') as stream:data=json.load(stream)
    assert set(data)=={k[-1] for k in tags}
    return {k:data[k[-1]] for k in tags}


def compare(tag,cert,bounds):
    code=code_for(tag)
    tests=[(k,v) for k,v in cert if k[0]=="p"]
    jobs={r:price(r) for r in {request(k,code,cut) for k,v in tests}}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    assert len(tests)==count
    return count,val


if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests margin")
    for tag,cert in weights().items():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
