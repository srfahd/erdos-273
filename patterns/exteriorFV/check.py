"""Common F at 70 and 210 with 270 outside both large regions."""
from functools import cache
from pathlib import Path
import gzip
import json
import sys
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from grouped40V import check as base
from ninthFV import check as prev
Q,t,core,cut,six=base.Q,base.t,base.core,base.cut,base.six
tags=("199","039","339","009","300","301","303","309")
code_for=base.code_for


def allowed(m,r,code,u,c):
    tag=code[-2]
    if m==88:return r%8==2*int(tag[0])
    if m==126:return r%6==4
    if m==270:return r%2==1
    if m==250 and tag[1]!="9":return r%2==int(tag[1]=="3")
    if m==112 and tag.startswith("30"):
        return r%2==1 if tag[2]=="9" else r%16==2*int(tag[2])
    return base.prev.allowed(m,r,code,u,c)


def position(z,t,j,k,params):
    q,path,e=params[-2]
    a,b,c=base.prev.position(z,t,j,k,params)
    a+=8*(path=="0")
    b+=z*int(j%3==0)+int(t%8==int(e))
    c+=int(t%4==int(q))
    return a,b,c,0,False


def lifts(z,odd,d,a):
    return int(z==0)+odd if d<=a else 0


@cache
def cell(z,caps,a,b,c,s,omit):
    d,e,f=caps
    assert a-a%40 in ((200,240,440) if z else (440,680,880))
    assert a%40 in (0,8) and not omit and not s
    assert b+1+z<=6 and (not z or 7*(1000-e)>=2000)
    odd=int(a-a%40 in ((240,440) if z else (680,880)))
    r=lifts(z,odd,d,a)
    if not r:return base.cell(z,caps,a,b,c,False)
    credit=Q()
    v=Q(200,1000-d)
    H=Q(max(0,min(a,800)-d),1000-d)
    U=1-H
    def B(i):
        return Q(max(0,1000*(b+i)-7*e),7*(1000-e))
    C=Q(max(0,1000*c-11*f),11*(1000-f))
    V=B(0)
    w=U if a>=880 else v*(5-r)/5
    assert 0<=w<=U and H>=0
    J=w*(B(1+z)-V)
    alpha=[1-Q(1000,p*(1000-cap)) for p,cap in zip((5,7,11),caps)]
    def high(i,j,k):
        X,Y,Z=[Q(1) if p or not w else 1-a/w for p,a,w in zip((i,j,k),(H,V,C),alpha)]
        if not i and not j and alpha[0]*alpha[1]:
            return max(Q(),X*Y-J/(alpha[0]*alpha[1]))*Z
        return X*Y*Z
    pure=(U*(1-V)-J)*(1-C)
    if a>=880:pure*=Q(1000-a,200)
    assert 0<=pure<=1
    return H,tuple(high(*bits) for bits in six.bits3),pure,credit


def request(k,code,cut):
    _,z,l,u,d,e,f,order=k
    job,strip,delta=base.prev.x.request(k,code,cut)
    assert not strip and not delta
    r=0
    if z<2:
        assert l>=2
        options={lifts(z,u%2,d,position(z,t,0,0,code[14:])[0])
                 for t in range(u,8,2**(l-1))}
        assert len(options)==1
        r=options.pop()
    return z,r,job


ordinary=prev.ordinary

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
    actual=prev.block.task(job,1)
    if not r:return actual
    shorter=ordinary(job,(70,210),1)
    return {m:((4-r)*actual[m]+r*shorter[m]+3)//4 for m in actual}


def install():
    base.install()
    six.positions=position
    six.cell=cell
    core.request=request
    core.allowed=allowed


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)==set(tags)
    return {t:data[t] for t in tags}


def run(tag,bounds,cert):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req={request(k,code,cut) for k,v in keys}
    jobs={r:price(r) for r in req}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    print(tag,count,val,flush=True)
    assert val>0


if __name__=="__main__":
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    assert sys.argv[3:] in (["--fast"],["--signed"])
    print("case tests margin")
    for tag,cert in weights().items():run(tag,bounds,cert)
