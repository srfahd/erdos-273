"""Two exclusions for the digit of 270 when 40 and 150 agree modulo 5."""
from pathlib import Path
from functools import cache
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from right150W import check as m
Q,t,core,cut,six=m.Q,m.t,m.core,m.cut,m.six
price,request=m.price,m.request
tags=tuple(q+d for q in "013" for d in "FW")


def code_for(tag):
    assert tag in tags
    code=m.m.code_for(tag[0]+"L")
    return (*code[:-2],tag,*code[-2:])


def allowed(n,r,code,u,c):
    if n==270:return r%6==0
    if n in (250,280):return r%2==0
    if n in (198,330):return r%6==4
    if n==420:return r%12 in (0,4,10)
    return m.m.allowed(n,r,code,u,c)


def position(z,t,j,k,params):
    tag=params[-3]
    a,b,c,_=m.m.position(z,t,j,k,params)
    a+=8+200*int(z==j==0)
    s=40*int(not z and t%4==1)
    if z==j==0:
        if tag[1]=="F":s+=200 if t%4==1 else 40
        if tag[1]=="W" and not t%2:s+=200
    return a-s,b,c,s


@cache
def cell(z,caps,a,b,c,s):
    assert not z or 7*(1000-caps[1])>=2000
    H,high,pure,_=m.bound(z,caps,min(a,800),b,c,1+z,z==1)
    if a>800:
        assert not z and a in (808,848) and caps[0]<800
        pure*=Q(1000-a,200)
    d=caps[0]
    return H,high,pure,Q(max(0,a+s-d)-max(0,a-d),1000-d)


def install():
    m.install()
    six.positions=position
    six.cell=cell
    core.allowed=allowed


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
    assert set(data)==set(tags)-{"1W"}
    return {k:data["3W" if k=="1W" else k] for k in tags}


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
