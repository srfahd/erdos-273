"""Digits of 270 compared with those of 40, 70 and 150 in orientation 101."""
from pathlib import Path
from functools import cache
import gzip
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from rightDistinctW import check as first
from n5V import check as lift
Q,t,prev,core,cut=first.Q,first.t,first.prev,first.core,first.cut

tags=tuple(d+q for d in "AD" for q in ("00","02","10","30o"))+(
    "A30i0","A30i2","A30i4","F30")


def code_for(tag):
    assert tag in tags
    code=first.code_for("L"+tag[1:3]+(tag[-1] if "i" in tag else "9"))
    return (*code[:-2],tag,*code[-2:])


def allowed(m,r,code,u,c):
    tag=code[-3]
    if m==600:return True
    if m==352:
        if "o" in tag:return r%8!=6
        if "i" in tag:return r%16==6
    return first.allowed(m,r,code,u,c)


def position(z,t,j,k,params):
    tag=params[-3]
    a,b,c=first.position(z,t,j,k,params)
    if "i" in tag and t==3:c+=1
    s=0
    if z==j==0:
        if tag[0]=="A" and t%4==1:s=200
        if tag[0] in "DF":s=40
    return a-s,b,c,s,tag[0]=="F"


@cache
def cell(z,caps,a,b,c,s,fractional):
    H,high,pure,_=first.cell(z,caps,a,b,c)
    if z:
        assert not s
        return H,high,pure,Q()
    d,e,f=caps
    assert d<=448<=a and a+s<=888
    if fractional:
        B,C=(Q(max(0,1000*n-p*k),p*(1000-k)) for n,p,k in ((b,7,e),(c,11,f)))
        J=Q(160,1000-d)*(Q(max(0,1000*(b+1)-7*e),7*(1000-e))-B)
        alpha=[1-Q(1000,p*(1000-k)) for p,k in zip((5,7,11),caps)]
        assert min(alpha)>0
        def coeff(i,j,k):
            X,Y,Z=[Q(1) if p else 1-a/w for p,a,w in zip((i,j,k),(H,B,C),alpha)]
            if not i and not j:return max(Q(),X*Y-J/(alpha[0]*alpha[1]))*Z
            return X*Y*Z
        high=tuple(coeff(*bits) for bits in t.prev.bits3)
        pure=((1-H)*(1-B)-J)*(1-C)
        assert 0<=pure<=1
    return H,high,pure,Q(s,1000-d)


def request(key,code,cut):
    return int(key[1]==0 and code[-3][0]=="F"),prev.request(key,code,cut)


def install():
    first.install()
    t.prev.positions=position
    t.prev.cell=cell
    core.allowed=allowed
    core.request=request


def source(tag):
    if len(tag)==3:return tag[1:3]
    return "i" if "i" in tag else "o"


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    from support101W.check import weights as original
    base=original()
    assert set(data)=={"30","o","i"}
    for q in ("00","02","10"):data[q]=base["L"+q+"9"]
    assert set(data)=={source(tag) for tag in tags}
    return {tag:data[source(tag)] for tag in tags}


def compare(tag,cert,bounds):
    code=code_for(tag)
    tests=[(k,v) for k,v in cert if k[0]=="p"]
    req={request(k,code,cut) for k,v in tests}
    jobs={r:lift.price(r) for r in req}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in tests)
    assert len(tests)==count
    credit=saving*10**15//sum(v for k,v in tests)
    return count,val,credit,val+credit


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
