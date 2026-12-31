"""Simultaneous positions of 198, 396 and the additional mark on 280 or 420."""
from pathlib import Path
import gzip,json,sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from spare100W import check as m

Q,t,core,cut,six=m.Q,m.t,m.core,m.cut,m.six
code_for,cell=m.code_for,m.cell
from cut100W.check import price
tags=tuple(y+i+h+p+s for s in "03" for y in "12" for i in "02"
           for h,p in ("X9","00","01","02","10","11","12"))


def allowed(n,r,code,u,c):
    y,i,h,p,s=code[-2]
    if n==420:return r%12==4
    if n==280:return r%8==2*int(i)
    if n==396:
        if h=="X":return r%6!=4
        return r%12==4+6*int(h)
    return m.allowed(n,r,(*code[:-2],"31G"+y+s,code[-1]),u,c)


def position(z,t,j,k,params):
    y,i,h,p,s=params[-2]
    a,b,c,lost=m.m.position(z,t,j,k,("31"+s,params[-1]))
    if z:
        c+=int(j%3==int(y))
        c+=int(h==str(t%2) and j%3==int(p))
    overlap=0
    if not z and not j and t%4!=int(s):
        overlap=40*lost
        lost=4
    active=int((z==1 and t%2==0) or t%4==int(i))
    return a-overlap,b,c,lost,overlap,z,active


def request(k,code,cut):
    y,i,h,p,s=code[-2]
    z,depth,job=m.request(k,code,cut)
    _,_,l,u,*_=k
    if z==1 and h!="X" and y!=p and l>=2 and u%2==int(h):
        assert depth==(1,)
        return z,(99,),job
    return z,depth,job


def compare(tag,cert,bounds):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    jobs={r:price(r) for r in {request(k,code,cut) for k,v in keys}}
    total=sum(v for k,v in keys)
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    credit=saving*10**15//total
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    return count,val,credit,val+credit


def install():
    m.install()
    six.positions=position
    core.allowed=allowed
    core.request=request


def weights():
    old=m.weights()
    with gzip.open(here/"weights.gz") as stream:
        extra=json.load(stream)
    return {tag:extra if tag.endswith("X93") else old["31F"+tag[0]+tag[-1]] for tag in tags}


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
