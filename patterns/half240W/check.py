"""Locate the half of 240 when 40 and 150 agree modulo 5."""
from functools import cache
from pathlib import Path
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from same60W import check as m
from ninth150W.check import price as price0, cell
Q,t,core,cut,six=m.Q,m.t,m.core,m.cut,m.six
tags=("00","02","10")+tuple(
    "3"+e+k for e in "024" for k in "01")


def code_for(tag):
    assert tag in tags
    code=m.code_for(tag[0]+"L")
    return (*code[:-2],tag,*code[-2:])


def allowed(n,r,code,u,c):
    tag=code[-3]
    if n==270:return r%6==0
    if n in (112,250,280):return r%2==0
    if n in (198,330,378,396):return r%6==4
    if n==420:return r%12 in (0,4,10)
    if n==336:return r%12==4 if len(tag)==2 else r%48==16
    if n==240:return r%6==0 and r%16==2*int(tag[1])
    return m.allowed(n,r,code,u,c)


def position(z,t,j,k,params):
    tag=params[-3]
    a,b,c,_=m.position(z,t,j,k,params)
    y=int(z==j==0)
    s=40*int(not z and t%4==1)
    if z and len(tag)>2:
        b=min(4,b+int(t%8==0)+int(j==int(tag[-1])))
    active=int(z==0 and t%8==int(tag[1]))
    a+=8+200*(y+active)
    s+=200*y*active
    return a-s,b,c,1+z-max(y,active),s


def request(k,code,cut):
    job,strip,delta=m.m.prev.x.request(k,code,cut)
    assert not strip and not delta
    _,z,l,u,*rest=k
    if z:return z,(1,),job
    e=int(code[-3][1])
    if e%2**(l-1)!=u:return 0,(1,),job
    if l==4:
        assert job[2][-1]==70
        return 0,(),job
    depths=(1,1,1,2) if l==1 else (1,3) if l==2 else (4,)
    return 0,depths,job


@cache
def price(row):
    z,depth,job=row
    if z:return price0(row)
    if not depth:return core.task(job)|{70:0}
    old=core.mixed[70]
    assert old==(1,0,1,1,0)
    vals={}
    try:
        for i in sorted(set(depth)):
            for j in (1,2):
                core.mixed[70]=(i,j,1,1,0)
                vals[i,j]=core.task(job)
    finally:
        core.mixed[70]=old
    n=6*len(depth)
    return {m:(sum(5*vals[i,1][m]+vals[i,2][m] for i in depth)+n-1)//n for m in core.mixed}


def install():
    m.install()
    if "--fast" in sys.argv:
        from spot240.four import accelerate
        core.task=accelerate
    six.positions=position
    six.cell=cell
    core.allowed=allowed
    core.request=request


def compare(tag,cert,bounds):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req={request(k,code,cut) for k,v in keys}
    jobs={r:price(r) for r in req}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    credit=saving*10**15//sum(v for k,v in keys)
    return count,val,credit,val+credit


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    def key(k):return k[:2]
    assert set(data)=={key(k) for k in tags}
    return {k:data[key(k)] for k in tags}


if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base credit margin")
    for tag,cert in weights().items():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
