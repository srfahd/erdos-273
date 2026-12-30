"""Common F at 70, 210 and 270 with 270 by 42."""
from functools import cache
from pathlib import Path
import gzip
import json
import sys
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from grouped40V import check as base
if __package__:
    from . import block
else:
    import block
Q,t,core,cut,six=base.Q,base.t,base.core,base.cut,base.six
tags=tuple(q+x for q in "013" for x in "BC")
code_for,allowed=base.code_for,base.allowed


def position(z,t,j,k,params):
    a,b,c,_=base.position(z,t,j,k,params)
    omit=z==1 and j==int(params[-2][1]=="C")
    s=40*int(omit and t%2)
    return a-s,b,c,s,omit


def lifts(z,odd,d):
    lower=200+240*(z==0)+odd*(40+200*(z==0))
    return (int(z==0)+odd) if d<=lower else 0


@cache
def cell(z,caps,a,b,c,s,omit):
    d,e,f=caps
    assert a in (200,240,400,440,600,680,880)
    assert not z or 7*(1000-e)>=2000
    credit=Q(max(0,a+s-d)-max(0,a-d),1000-d)
    if omit:
        assert z and a in (400,600)
        return (*base.cell(z,caps,a,b,c,True)[:3],credit)
    assert not s
    odd=int(a in ((240,440) if z else (680,880)))
    r=lifts(z,odd,d)
    if not r and a!=880:return base.cell(z,caps,a,b,c,False)
    v=Q(200,1000-d)
    H=Q(min(a,800)-d,1000-d)
    U=1-H
    def B(i):
        return Q(max(0,1000*(b+i)-7*e),7*(1000-e))
    C=Q(max(0,1000*c-11*f),11*(1000-f))
    V=B(0)
    width=U if a==880 else v*(5-r)/5
    assert 0<=width<=U and H>=0
    J=width*(B(1+z)-V)
    alpha=[1-Q(1000,p*(1000-cap)) for p,cap in zip((5,7,11),caps)]
    def high(i,j,k):
        X,Y,Z=[Q(1) if p or not w else 1-a/w for p,a,w in zip((i,j,k),(H,V,C),alpha)]
        if not i and not j and alpha[0]*alpha[1]:
            return max(Q(),X*Y-J/(alpha[0]*alpha[1]))*Z
        return X*Y*Z
    pure=(U*(1-V)-J)*(1-C)
    if a==880:pure*=Q(120,200)
    assert 0<=pure<=1
    return H,tuple(high(*bits) for bits in six.bits3),pure,credit


def request(k,code,cut):
    _,z,l,u,d,e,f,order=k
    job,strip,delta=base.prev.x.request(k,code,cut)
    assert not strip and not delta
    if z<2:assert l>=2
    r=lifts(z,u%2,d) if z<2 else 0
    return z,r,job


@cache
def ordinary(job,targets,depth):
    old={m:core.mixed[m] for m in targets}
    try:
        for m in old:
            assert old[m][2:]==(1,1,0)
            core.mixed[m]=(1,depth,2,1,0)
        return core.task(job)
    finally:
        core.mixed.update(old)


@cache
def price(req):
    z,r,job=req
    if z>=2:return core.task(job)
    if z==0:
        actual=core.task(job)
        if not r:return actual
        shorter=ordinary(job,(70,),0)
        return {m:((4-r)*actual[m]+r*shorter[m]+3)//4 for m in actual}
    shape,caps,order,bands=job
    first=(70,210)+tuple(m for m in order if m not in (70,210))
    job=shape,caps,first,bands
    rows=[]
    for depth,w in ((1,5),(2,1)):
        rows.append((w*(4-r),block.task(job,depth)))
        if r:rows.append((w*r,ordinary(job,(70,210),depth)))
    assert sum(w for w,_ in rows)==24
    return {m:(sum(w*row[m] for w,row in rows)+23)//24 for m in order}


def install():
    base.install()
    six.positions=position
    six.cell=cell
    core.request=request


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)==set("013")
    return {t:data[t[0]] for t in tags}


def run(tag,bounds,cert):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req={request(k,code,cut) for k,v in keys}
    jobs={r:price(r) for r in req}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    credit=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    add=credit*10**15//sum(v for k,v in keys)
    print(tag,count,val,add,val+add,flush=True)
    assert val+add>0


if __name__=="__main__":
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    assert sys.argv[3:] in (["--fast"],["--signed"])
    print("case tests base credit margin")
    for tag,cert in weights().items():run(tag,bounds,cert)
