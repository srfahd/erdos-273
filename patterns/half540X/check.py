"""Restrict 540 on H when 180 lies in the progression of 30."""
from functools import cache
from pathlib import Path
import gzip
import json
import sys
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from supportDKX import check as m
from third70X import check as third
core,cut,t,source=m.core,m.cut,m.t,m.source
cell=third.cell
factors=m.factors


def code_for(tag):
    code=m.code_for(tag[:6])
    z,j,i=map(int,tag[6:])
    assert z in (0,1) and j in range(2+2*z)
    assert i in ((0,2,4,6) if tag[:8]=="3XL01700" else (9,))
    return (*code[:22],z,j,i,*code[22:])


def position(z,t,j,k,params):
    a,b,c,omit=m.position(z,t,j,k,(*params[:8],*params[11:]))
    region,row,i=params[8:11]
    if z==region and not t%2 and j==row:
        assert not omit
        a+=200
        omit=not z
    if z and t%8==i:
        b=min(5,b+1)
    return a,b,c,omit


def allowed(n,a,code,v,c):
    if n==540:return a%3==code[22] and a%4==0
    if n==336 and code[24]!=9:return a%6==4 and a%16==2*code[24]
    return m.allowed(n,a,code,v,c)


def request(k,code,cut):
    return code[22]==0,m.request(k,code,cut)


@cache
def price(req):
    shorten,(w,fixed,(z,depths,job))=req
    if not shorten or z or not depths:return m.price(req[1])
    assert not w and not fixed and depths in ((1,),(2,))
    old=core.mixed[70]
    assert old==(1,0,1,1,0)
    try:
        core.mixed[70]=(2,1,1,1,0)
        full=core.task(job)
        core.mixed[70]=(2,2,1,1,0)
        short=core.task(job)
    finally:
        core.mixed[70]=old
    return {n:(5*full[n]+short[n]+5)//6 for n in full}


def install():
    m.install()
    m.dg.prev.prev.prev.m.six.positions=position
    m.dg.prev.prev.prev.m.six.cell=cell
    core.allowed=allowed
    core.request=request


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    used=set()
    for tag,cert in m.weights():
        for z in "01":
            for j in ("01" if z=="0" else "0123"):
                for i in ("0246" if tag+z+j=="3XL01700" else "9"):
                    key=tag+z+i
                    if key in data:used.add(key)
                    yield tag+z+j+i,data.get(key,cert)
    assert used==set(data) and len(used)==11


def compare(tag,cert,bounds):
    code=code_for(tag)
    tests=[(key,v) for key,v in cert if key[0]=="p"]
    jobs={r:price(r) for r in {request(k,code,cut) for k,v in tests}}
    n,val=core.check(code,cut,None,cert,bounds,jobs)
    assert n==len(tests)
    weight=sum(v for _,v in tests)
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in tests)
    credit=saving*10**15//weight
    assert credit>=0
    return n,val,credit,val+credit


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base intersection margin")
    for tag,cert in weights():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
