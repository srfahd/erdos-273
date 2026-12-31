"""Compare 100 with 40 in orientation 101."""
from pathlib import Path
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from same60W import check as m
from functools import cache
Q,t,core,cut,six=m.Q,m.t,m.core,m.cut,m.six
price,code_for=m.price,m.code_for
tags=tuple(q+d for q in "013" for d in "LBC")


def allowed(n,r,code,u,c):
    if n==270:return r%6==(0 if code[-2][1]=="L" else 4)
    if n in (250,280):return r%2==0
    if n==420:return r%6 in (0,4)
    if n in (198,330):return r%6==4
    return m.allowed(n,r,code,u,c)


def position(z,t,j,k,params):
    q,path=params[-2]
    a,b,c,_=m.position(z,t,j,k,params)
    a+=8+200*(path=="L" and not z and not j)
    s=40*(t%4==1)
    return a-s,b,c,False,s


def request(k,code,cut):
    job,strip,delta=m.m.prev.x.request(k,code,cut)
    assert not strip and not delta
    return k[1],(1,),job


@cache
def cell(z,caps,a,b,c,omit,s):
    H,high,pure,_=m.cell(z,caps,min(a,800),b,c,omit)
    if a>800:
        assert not z and a<=888 and caps[0]<800
        pure*=Q(1000-a,200)
    d=caps[0]
    credit=Q(max(0,a+s-d)-max(0,a-d),1000-d)
    return H,high,pure,credit


def install():
    m.install()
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
    assert set(data)=={k.replace("C","B") for k in tags}
    return {k:data[k.replace("C","B")] for k in tags}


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
