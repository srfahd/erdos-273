"""The final two relative eighths of 112 and 336 in UFW."""
from pathlib import Path
import gzip,json,sys
from functools import cache
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from both240W import check as m
from end0BCDV import check as both
core,t,six,cut,Q=m.core,m.t,m.six,m.cut,m.Q
tags=tuple(h+i+ky for h in "13" for i in "24" for ky in ("00","01","10","11","12"))
cell=m.cell


def code_for(tag):
    assert tag in tags
    code=m.code_for("3"+tag[0]+"D"+tag[2])
    return (*code[:-3],tag,*code[-2:])


def allowed(n,r,code,u,c):
    h,i,k,y=code[-3]
    if n==112:return r%16==2*int(i)
    return m.allowed(n,r,(*code[:-3],"3"+h+"D"+k,*code[-2:]),u,c)


def position(z,t,j,k,params):
    h,i,u,y=params[-3]
    base=(*params[:-3],"3"+h+"Y"+u,*params[-2:])
    a,b,c,n,s=m.position(z,t,j,k,base)
    b=min(4,b+int(t%8==int(i))+z*(t%8==0))
    c+=z*(j%3==int(y))
    return a,b,c,n,s


def request(key,code,cut):
    h,i,k,y=map(int,code[-3])
    z,_,job=m.prev.request(key,code,cut)
    width=key[2] if not z and h in range(key[3],8,2**(key[2]-1)) else 0
    return (2 if z==1 and k==1 else 0),(z,width,job)


@cache
def price(row):
    flag,orig=row
    if not flag:return m.price(orig)
    z,how,job=orig
    assert z==1 and job[3][0]==job[3][1] and flag==2
    return both.price((flag,((),(),(z,(1,),job))))


def install():
    m.install()
    six.positions=position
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
    def key(k):return k[:3] if k[2]=="0" else k[0]+"21"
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
