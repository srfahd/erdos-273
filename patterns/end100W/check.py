"""Both distinguished lifts on the row of the pair in 101-023-0123."""
from pathlib import Path
from functools import cache
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from cut100W import check as m
from n5V.check import virtual
Q,t,core,cut,six=m.Q,m.t,m.core,m.cut,m.six
cell,allowed=m.cell,m.allowed
tags=tuple(q+j+y for q in "013" for j in "X01"
           for y in ("9" if j=="X" else "01" if j=="0" else "012"))


def code_for(tag):
    q,u,y=tag
    return m.code_for(q+"A"+u+"99"+y+"99")


def position(z,t,j,k,params):
    a,b,c,lost,s,mark,p=m.position(z,t,j,k,params)
    assert not p and not s
    if not z and t%4!=1:lost+=1
    return a,b,c,lost,s,mark,p


def count(z,l,u):
    if z or l<2:return 0
    if not u%2:return 1
    return 2 if l>=3 and u%4==3 else 0


def request(key,code,cut):
    _,z,l,u,d,*_=key
    r=count(z,l,u)
    data=m.request(key,code,cut)
    if r:
        assert data[1]==(1,) and d<=488
    return r,data


@cache
def price(req):
    r,data=req
    base=m.price(data)
    if not r:return base
    other=virtual(data[2])
    return {n:((4-r)*base[n]+r*other[n]+3)//4 for n in base}


def saving(key,code):
    _,z,l,u,d,e,f,_=key
    value=t.envelope(z,l,u,(d,e,f),code)[3]
    r=count(z,l,u)
    if r:
        B=lambda b:Q(max(0,1000*b-7*e),7*(1000-e))
        b=int(u%2==0)
        value-=Q(40*r,1000-d)*(B(b+1)-B(b))/(3*2**l)
        assert value>=0
    return value


def install():
    m.install()
    six.positions=position
    core.request=request


def compare(tag,cert,bounds):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req={request(k,code,cut) for k,v in keys}
    jobs={r:price(r) for r in req}
    total=sum(v*saving(k,code) for k,v in keys)
    credit=total*10**15//sum(v for k,v in keys)
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    return count,val,credit,val+credit


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)==set("013")
    other=m.weights()
    return {k:other[k[0]+"FX99999"] if k[1]=="X" else data[k[0]] for k in tags}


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
