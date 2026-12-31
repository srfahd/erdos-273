"""The two thirds at 198 and 396 when 88 shares the quarter of 40."""
from functools import cache
from pathlib import Path
from itertools import product
import sys
import gzip
import json
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from loc198X import check as m
from end3FS0 import check as mixed
from pairedFast import accel
core,cut,t,source=m.core,m.cut,m.t,m.source
tags=tuple("1XL0"+h+y+w for h,y,w in product("01","012","012"))


def code_for(tag):
    h,y,w=map(int,tag[4:])
    assert tag in tags
    code=m.m.code_for(tag[:4])
    return (*code[:14],9,9,h,y,w,*code[14:])


def allowed(n,a,code,v,c):
    if n==198:return a%6==4
    if n==396:return a%6==4 and a%4==2*code[16]
    return m.allowed(n,a,code,v,c)


def position(z,t,j,k,params):
    q,i,h,y,w=params[:5]
    assert q==i==9
    a,b,c,s,omit,large=m.m.position(z,t,j,k,params[5:])
    assert not s and large
    if z:
        c+=int(j%3==y)+int(t%2==h and j%3==w)
    return a,b,c,omit


@cache
def cell(z,caps,a,b,c,omit):
    if not z:return m.cell(z,caps,a,b,c,omit,0)
    assert not omit and a+8<=448 and b<=4 and c<=5
    return mixed.cell(z,caps,a+8,b,c,0,False,False,0,1)


def request(key,code,cut):
    _,z,l,u=key[:4]
    h,y,w=code[16:19]
    combine=y!=w and z==1 and l>=2 and u%2==h
    return combine,m.request(key,code,cut)


@cache
def price(req):
    flag,original=req
    if not flag:return m.price(original)
    width,fixed,(z,depths,job)=original
    shape,caps,order,bands=job
    assert bands[0]==bands[1] and not width and not fixed and z==1 and depths==(1,)
    order=tuple(n for n in order if n!=396)+(396,)
    old=accel.mixed[198]
    assert old==(1,2,0,0,1) and accel.mixed[396]==(2,2,0,0,1)
    first=accel.task((shape,caps,order,bands))
    try:
        accel.mixed[198]=(1,1,0,0,1)
        second=accel.task((shape,caps,order,bands))
    finally:
        accel.mixed[198]=old
    return {n:0 if n==396 else (first[n]+second[n]+1)//2 for n in first}


def install():
    m.install()
    m.six.positions=position
    m.six.cell=cell
    core.allowed=allowed
    core.request=request


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)=={"0S","0D","1S","1D"}
    for tag in tags:
        h,y,w=tag[4:]
        yield tag,data[h+("S" if y==w else "D")]


def compare(tag,cert,bounds):
    code=code_for(tag)
    tests=[(key,v) for key,v in cert if key[0]=="p"]
    req=[request(key,code,cut) for key,v in tests]
    jobs={r:price(r) for r in set(req)}
    n,val=core.check(code,cut,None,cert,bounds,jobs)
    assert n==len(tests)
    weight=sum(v for _,v in tests)
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in tests)
    credit=saving*10**15//weight
    assert credit>=0
    return n,sum(int(k) for k,r in req),val,credit,val+credit


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests combined base intersection margin")
    for tag,cert in weights():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
