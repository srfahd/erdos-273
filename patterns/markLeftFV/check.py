"""Simultaneous marks in the common-F case with 270 by 30."""
from pathlib import Path
from functools import cache
from itertools import product
import gzip
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from moreLeftFV import check as prev
from markRightFV import check as other
Q,t,core,cut,six=prev.Q,prev.t,prev.core,prev.cut,prev.six
request,price,factors=prev.request,prev.price,prev.factors
tags=tuple(e+i+q for e,i,q in product("24","0246","02") if e+i!="46")


def code_for(tag):
    head=prev.code_for("3N0")
    return (*head[:-2],tag,*head[-2:])


@cache
def support():
    rows={}
    path=prev.here/"support.txt"
    source=path.read_text().splitlines()
    assert source[-1]=="PASS"
    for line in source[3:-1]:
        m,d,*rest=map(int,line.split())
        assert m not in rows and 144%d==0 and m%d==0
        rows[m]=(d,set(rest))
    assert len(rows)==82
    return rows


def allowed(m,r,code,u,c):
    if not prev.allowed(m,r,code,u,c):return False
    if m in support():
        d,S=support()[m]
        if r%d not in S:return False
    e,i,q=map(int,code[14])
    if m==336:return r%16==2*i
    if m==280:return r%8==2*q
    if m==240:return r%16==2*e
    if m==352:return r%16==6
    return True


def position(z,t,j,k,params):
    e,i,q=map(int,params[0])
    a,b,c,s,omit,odd,case=prev.position(z,t,j,k,params[1:])
    assert not omit
    a+=200*((not z) and t%8==e)
    b+=z*(t%8==i)
    c+=t==3
    extra=(t%4==q)+z*(not odd)
    return a,b,c,s,False,odd,(extra,case)


@cache
def cell(z,caps,a,b,c,s,omit,odd,params):
    extra,case=params
    if not z and a==848:
        assert not odd and not s and not omit and b+1+extra<=6
        d,e,f=caps
        v,x,y=(Q(1000,p*(1000-cap)) for p,cap in zip((5,7,11),caps))
        B=lambda i: Q(max(0,1000*(b+i)-7*e),7*(1000-e))
        L=Q(max(0,1000*c-11*f),11*(1000-f))
        def high(i,j,k):
            return ((1 if i or v==1 else 0)
                    *(1 if j or x==1 else 1-B(0)/(1-x))
                    *(1 if k or y==1 else 1-L/(1-y)))
        pure=Q(152,1000-d)*(1-B(1+extra))*(1-L)
        return 1-v,tuple(high(*bits) for bits in six.bits3),pure,Q()
    if not z and not extra:return prev.cell(z,caps,a,b,c,s,omit,odd,case)
    assert not s and not omit
    return other.cell(z,caps,a,b,c,s,omit,odd,params)


def install():
    prev.install()
    six.positions=position
    six.cell=cell
    core.allowed=allowed


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)==set(tags)
    return {t:data[t] for t in tags}


def run(tag,bounds,cert):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req={request(k,code,cut) for k,v in keys}
    jobs={r:price(r) for r in req}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    credit=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    add=credit*10**15//sum(v for k,v in keys)
    print(tag,count,val,add,val+add,flush=True)
    assert val+add>0


if __name__=="__main__":
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    assert sys.argv[3:] in (["--fast"],["--signed"])
    print("case tests base credit margin")
    for tag,cert in weights().items():run(tag,bounds,cert)
