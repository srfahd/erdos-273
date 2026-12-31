"""Shorten both conditions at 11 in the small grid, or unite 126 with 378."""
from pathlib import Path
from functools import cache
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from zone198DV import check as m
from end0BCDV import check as union
core,cut,t,Q=m.core,m.cut,m.t,m.Q
ninths,cell=m.ninths,m.cell
cases=tuple(tag+u for tag in m.m.tags for u in ninths[tag[1]])
assert len(cases)==len(set(cases))==44


def height(tag):
    return 24 if tag[0]=="0" and int(tag[-1])%3==0 else 27


def slot(tag):
    if int(tag[-1])%3==0:
        if tag[0]=="0" and tag[3]=="2":return 0
        if tag[0]=="3" and tag[1] in "BC":return 3
    return 99


def code_for(tag):
    assert tag in cases
    a=m.m.code_for(tag[:4])
    return (*a[:14],slot(tag),int(tag[-1]),*a[14:])


def allowed(n,a,code,u,c):
    if n in (198,396):return a%6==5
    if n==400:return a%2==0
    if n==352:
        if code[14]<16:return a%16==2*code[14]
        return a%8==2*int(code[-2][0])
    return m.allowed(n,a,code,u,c)


def position(z,t,j,k,params):
    a,b,c,s,omit,large=m.position(z,t,j,k,params)
    return a,b,c+int(t==params[0]),s,omit,large


def request(key,code,cut):
    z=key[1]
    q=code[-2][0]
    flag=int(z==1 and code[15]%3!=0)*2
    if z==5 and int(q)==0 and code[15]%3==0:flag=24
    return flag,m.request(key,code,cut)


@cache
def price(req):
    flag,original=req
    if flag!=24:return union.price(req)
    width,fixed,(z,depths,job)=original
    assert z==5 and not width and not fixed and depths==(1,)
    assert job[0]==((47,)*41,5)
    normal=m.price(original)
    old=core.mixed[198],core.mixed[396]
    assert old==((1,2,0,0,1),(2,2,0,0,1))
    try:
        core.mixed[198]=(1,3,0,0,1)
        core.mixed[396]=(2,3,0,0,1)
        short=core.task(job)
    finally:
        core.mixed[198],core.mixed[396]=old
    return {n:(5*normal[n]+short[n]+5)//6 for n in normal}


def install():
    m.install()
    m.m.six.positions=position
    core.allowed=allowed
    core.request=request


def source(tag):
    key=m.m.source(tag[:4])
    if key[0]=="0" or key[:2]=="3B":key+="d" if int(tag[-1])%3 else "s"
    return key


def weights():
    with gzip.open(here/'weights.gz') as stream:data=json.load(stream)
    assert len(data)==13 and set(data)=={source(k) for k in cases}
    for tag in cases:yield tag,data[source(tag)]


def compare(tag,cert,bounds):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=='p']
    jobs={r:price(r) for r in {request(k,code,cut) for k,v in keys}}
    total=sum(v for k,v in keys)
    n,val=core.check(code,cut,None,cert,bounds,jobs)
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    credit=saving*10**15//total
    assert n==len(keys) and credit>=0
    return n,val,credit,val+credit


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base credit margin")
    for tag,cert in weights():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
