"""Bind 180, 280, 336 and 420 in the three remaining tags of type D."""
from pathlib import Path
from itertools import product
from functools import cache
import gzip
import json
import sys
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from end3BC import check as prev
base,m,original=prev.base,prev.m,prev.original
Q,allowed,envelope,compare=m.Q,prev.allowed,prev.envelope,prev.compare
tags=("0DS0","0DS2","3DS0")


def code_for(tag,u,q,i,r):
    head=m.code_for(tag)
    assert tag in tags and head[14:]==(int(tag[3]),"small",tag[:2],"111")
    assert i!=head[14]
    return (*head[:14],(q,i,r,4),"A",u,3,*head[14:])


def positions(z,t,j,k,params):
    quad,out,u,y=params[:4]
    assert out=="A" and u in (0,1) and params[-2] in ("0D","3D")
    a,b,c,s,omit,large,p,r=prev.prev.prev.prior.position(z,t,j,k,(quad,*params[4:]))
    assert not large
    if z:
        assert y in (0,1,2)
        c+=int(j%3==y)
    elif not t%2 and j%3==u:
        assert a==(640 if not j else 440) and not omit and not s
        a+=200
    return a,b,c,s,omit,large,p,r


@cache
def cell(z,caps,a,b,c,s,omit,large,p,rect):
    if z or omit or a<800:return prev.cell(z,caps,a,b,c,s,omit,large,p,rect)
    assert a==840 and not s and b<=2 and c<=2 and p<=2 and not large and not rect
    d,e,f=caps
    def rem(n,u,k):return min(Q(1),Q((n-k)*1000,n*(1000-u)))
    Y,Z=rem(7,e,b),rem(11,f,c)
    pure=Q(160,1000-d)*rem(7,e,b+1+p)*Z
    v=Q(200,1000-d)
    x=Q(1000,7*(1000-e))
    y=Q(1000,11*(1000-f))
    assert 0<min(x,y,v)<=max(x,y,v)<1
    high=tuple(i*(1 if j else (Y-x)/(1-x))*(1 if k else (Z-y)/(1-y)) for i,j,k in m.six.bits3)
    return 1-v,high,pure,Q()


def install():
    bounds,_,_=base.setup()
    m.core.allowed=allowed
    m.six.positions=positions
    m.six.cell=cell
    m.t.envelope=envelope
    return bounds


def cases():
    for tag in tags:
        for u,q,i,r in product((0,1),(0,2),(0,2,4,6),(0,4,10)):
            if i!=int(tag[-1]):yield tag,u,q,i,r


def key(tag,u,q,i,r):
    return f"{tag}/{q}{i}/"+("K" if r==10 and tag[0]=="0" else "H")


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)=={key(*args) for args in cases()} and len(data)==30
    for args in cases():yield args,data[key(*args)]


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    bounds=install()
    print("case third180 quarter280 eighth336 residue420 tests base singleton intersection margin")
    for args,cert in weights():
        result=compare(code_for(*args),cert,bounds)
        print(*args,*result,flush=True)
        assert result[-1]>0
