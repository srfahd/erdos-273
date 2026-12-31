"""Third of 198 and half of 396 for 270 by 42."""
from functools import cache
from itertools import product
from pathlib import Path
import gzip
import json
import sys
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from restore112DV import check as prev
core,cut,t,m,Q=prev.core,prev.cut,prev.t,prev.m,prev.Q
request,price=m.request,m.price
tags=tuple("3"+d+"L9"+h+y for d,h,y in product("BC","01","012"))


def code_for(tag):
    assert tag in tags
    code=m.code_for(tag[:4])
    return (*code[:14],*map(int,tag[4:]),*code[14:])


def allowed(n,a,code,v,c):
    if n==336:return a%48==16
    if n==396:return a%12==4+6*code[14]
    return prev.allowed(n,a,code,v,c)


def position(z,t,j,k,params):
    h,y=params[:2]
    a,b,c,s,omit,large=m.position(z,t,j,k,params[2:])
    if z:
        b+=int(t%8==0)
        c+=int(j%3==y)
    return a,b,c,s,omit,large


@cache
def cell(z,caps,a,b,c,s,omit,large):
    H,high,pure,credit=prev.cell(z,caps,a,b,c,s,omit,large)
    if not z:return H,high,pure,credit
    assert not credit and b<=4 and c<=4 and a+8<=648
    d,e,f=caps
    B=lambda j:Q(max(0,(b+j)*1000-7*e),7*(1000-e))
    C=lambda j:Q(max(0,(c+j)*1000-11*f),11*(1000-f))
    W=Q(200-min(160,max(0,d-a-8)),1000-d)
    v=Q(200,1000-d)
    assert 0<W<=v<=1-H
    saving=C(0)*((1-H)*B(0)+W*(B(2)-B(0)))+B(0)*v*(C(1)-C(0))
    return H,high,pure,saving


def install():
    prev.install()
    prev.six.cell=cell
    prev.six.positions=position
    core.allowed=allowed


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)==set(("0","B1","C1"))
    for tag in tags:yield tag,data["0" if tag[4]=="0" else tag[1]+"1"]


def compare(tag,cert,bounds):
    code=code_for(tag)
    tests=[(k,v) for k,v in cert if k[0]=="p"]
    requests={request(k,code,cut) for k,v in tests}
    jobs={r:price(r) for r in requests}
    n,val=core.check(code,cut,None,cert,bounds,jobs)
    credit=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in tests)*10**15//sum(v for k,v in tests)
    assert n==len(tests) and credit>=0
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
