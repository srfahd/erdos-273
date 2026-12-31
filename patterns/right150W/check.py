"""Exclude 270 in the progression of 42 if 40 and 150 agree modulo 5."""
from pathlib import Path
from functools import cache
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from same60W import check as m
from halves02.check import bound
Q,t,core,cut,six=m.Q,m.t,m.core,m.cut,m.six
price=m.price
tags=("0B","0C","1B","1C","3BX","3CX","3B0","3B1","3C0","3C1","3C2")


def code_for(tag):
    assert tag in tags
    code=m.code_for(tag[:2])
    return (*code[:-2],tag,*code[-2:])


def allowed(n,r,code,u,c):
    tag=code[-3]
    if n in (250,280):return r%2==0
    if n in (198,330):return r%6==4
    if n==420:return r%12 in (0,4,10)
    if n==336 and tag[0]=="3":
        return r%12!=4 if tag[2]=="X" else r%48==16
    return m.allowed(n,r,code,u,c)


def position(z,t,j,k,params):
    tag=params[-3]
    a,b,c,_=m.position(z,t,j,k,params)
    if z==1 and tag[0]=="3" and tag[2]!="X":
        b+=int(t%8==0)
        c+=int(j%3==int(tag[2]))
    s=40*int(not z and t%4==1)
    return a+8-s,b,c,s


@cache
def cell(z,caps,a,b,c,s):
    assert a<=648 and b+1+z<=6 and (not z or 7*(1000-caps[1])>=2000)
    H,high,pure,sav=bound(z,caps,a,b,c,1+z,z==1)
    if z:
        assert not s
        return H,high,pure,sav
    d=caps[0]
    return H,high,pure,Q(max(0,a+s-d)-max(0,a-d),1000-d)


def request(k,code,cut):
    job,strip,delta=m.m.prev.x.request(k,code,cut)
    assert not strip and not delta
    return k[1],(1,),job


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
    assert set(data)=={"0","1","X","3"}
    return {k:data["X" if k.endswith("X") else k[0]] for k in tags}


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
