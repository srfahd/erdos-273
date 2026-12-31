"""Locate private points of 250 in both progressions."""
from pathlib import Path
import sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from digitX import check as dg
from thirdX import check as old
from small280V import check as base
from functools import cache
import gzip
import json
if not __debug__:raise RuntimeError("Enable assertions")
core,cut,t,prev=dg.core,dg.cut,dg.t,dg.prev
source=dg.source


def code_for(tag):
    assert tag[:-1] in prev.cases and tag[-1] in "01"
    tmp=prev.code_for(tag[:6]+"0")
    return (*tmp[:20],9,int(tag[-1]),*tmp[21:-3],"small" if tag[-1]=="0" else "large",*tmp[-2:])


def allowed(n,a,code,v,c):
    if n==250:return a%2==0
    return dg.allowed(n,a,code,v,c)


def position(z,t,j,k,params):
    p=(*params[:6],*params[8:-3],"large",*params[-2:])
    return (*prev.prev.position(z,t,j,k,p),z==params[7])


@cache
def cell(z,caps,a,b,c,omit,remove):
    if not remove:return old.cell(z,caps,a,b,c,omit)
    if z:
        assert a>=8
        return old.cell(z,caps,a-8,b,c,omit)
    return base.cell(z,caps,a,b,c,0,omit,False)


def request(k,code,cut):
    _,z,l,u,*rest=k
    return z==code[21],base.request(k,code,cut)


@cache
def price(r):
    remove,req=r
    result=base.price(req)
    return result|{250:0} if remove else result


def place(cert,z0):
    out=[]
    for k,v in cert:
        if k[0]=="p" and k[1]==z0:
            _,z,l,u,*rest=k
            a=[n for n in k[-1] if n!=250]
            a.insert(len(a)-(z==0 and l>1 and u%2),250)
            k=[*k[:-1],a]
        out.append((k,v))
    return out


def install():
    old.install()
    old.m.six.positions=position
    old.m.six.cell=cell
    core.allowed=allowed
    core.request=request


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)=={k+z for k in prev.cases for z in "01"}
    for k in prev.cases:
        for j in (0,1):
            tag=k+str(j)
            yield tag,place(data[tag],j)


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
    rates=[sum(v*base.Q(1000,1000-d) for (_,z,l,u,d,e,f,order),v in tests
               if z==code[21] and i%2**(l-1)==u) for i in range(8)]
    assert all(r>0 for r in rates)
    margin=val+credit
    M=6000
    def minimum(mult):
        remaining=margin*M*mult*weight
        for i,v in enumerate(sorted(rates*mult,reverse=True)):
            remaining-=v*10**15
            if remaining<=0:return i+1
        raise AssertionError("all lifts exhausted")
    return n,val,credit,margin,minimum(1),minimum(3)


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base intersection margin lifts6000 lifts18000")
    for tag,cert in weights():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert min(result[-3:])>0
