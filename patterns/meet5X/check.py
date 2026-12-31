"""Height restrictions on the classes of 180 and 270 in transformed region 5."""
from functools import cache
from pathlib import Path
import sys
import gzip
import json
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from outsideX import check as m
core,cut,t,source=m.core,m.cut,m.t,m.source
position,cell=m.position,m.cell
cases=tuple(k+h+d+"x" for k in ("0XL0","0XL2","3XL0") for h in "01"
            for d in "AU" if k+h!="3XL01")+tuple("3XL01"+d+s for d in "AU" for s in "XI")


def code_for(tag):
    h,y=map(int,(tag[4],tag[-1]))
    assert tag[:-1] in cases and y in (0,1,2)
    mode,slot=tag[5:7]
    code=m.m.m.code_for(tag[:4])
    return (*code[:14],9,9,h,y,mode,slot,*code[14:])


def allowed(n,a,code,v,c):
    if n==270:return a%6==5
    if n==180:return a%12==11
    if n==336:return a%12==4
    return m.allowed(n,a,code,v,c)


def request(key,code,cut):
    return code[18]=="U" and key[1]==5,m.request(key,code,cut)


@cache
def price(req):
    flag,original=req
    w,fixed,(z,d,job)=original
    if z!=5:return m.price(original)
    shape,caps,order,bands=job
    assert shape==((47,)*41,5) and d==(1,) and not w and not fixed
    if flag:order=tuple(n for n in order if n!=270)+(270,)
    assert core.mixed[270]==(1,3,1,0,0)
    old=core.mixed[180]
    assert old==(2,2,1,0,0)
    task=shape,caps,order,bands
    normal=core.task(task)
    try:
        core.mixed[180]=(2,1 if flag else 3,1,0,0)
        changed=core.task(task)
    finally:
        core.mixed[180]=old
    i,j=(5,9) if flag else (5,1)
    return {n:0 if flag and n==270 else (i*normal[n]+j*changed[n]+i+j-1)//(i+j)
            for n in normal}


def install():
    m.install()
    core.allowed=allowed
    core.request=request


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)==set(cases)
    for k in cases:
        for y in "012":yield k+y,data[k]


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
