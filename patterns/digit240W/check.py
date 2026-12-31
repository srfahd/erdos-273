"""Determine the digit of 240 when 40 and 150 agree modulo 5."""
from functools import cache
from pathlib import Path
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from same60W import check as m
from ninth150W.check import request, price
from halves02.check import bound
Q,t,core,cut,six=m.Q,m.t,m.core,m.cut,m.six
tags=("00","01","02","03","10","11","13")+tuple(
    "3"+e+k for e in "01234" for k in "01")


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
    if not z and t%8==int(tag[1]):
        a+=200
        s+=40
    return a+8+200*y-s,b,c,1+z-y,s


@cache
def cell(z,caps,a,b,c,n,s):
    assert not z or 7*(1000-caps[1])>=2000
    H,high,pure,sav=bound(z,caps,min(a,800),b,c,n,z==1)
    if a>800:
        assert not z and a in (808,848,1008) and caps[0]<800
        pure*=Q(max(0,1000-a),200)
        if a==1008:
            assert not n and a+s in (1048,1088)
            high=tuple(Q(0) for _ in high)
    d=caps[0]
    credit=Q(max(0,a+s-d)-max(0,min(a,1000)-d),1000-d)
    return H,high,pure,sav if z else credit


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
