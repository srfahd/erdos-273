"""Test both positions of 270 relative to 126 with 88 in quarter 3."""
from pathlib import Path
from itertools import product
import gzip
import json
import sys
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from leftDV import check as prev
base,m,original=prev.base,prev.m,prev.prev.original
allowed,cell=prev.prev.allowed,prev.prev.cell
envelope,compare=prev.envelope,prev.compare


def code_for(tag,q,i,r):
    head=m.code_for(tag)
    assert tag in ("3BS0","3CS0") and head[14:]==(0,"small",tag[:2],"111")
    return (*head[:14],(q,i,r,4),"A",0,3,*head[14:])


def positions(z,t,j,k,params):
    quad,out,u,y=params[:4]
    assert out=="A" and u==0 and params[-2] in ("3B","3C")
    a,b,c,s,omit,large,p,r=prev.prev.prior.position(z,t,j,k,(quad,*params[4:]))
    assert not s and not large
    if z:
        assert y in (0,1,2)
        c+=int(j%3==y)
    elif not t%2 and j%3==u:
        assert a==440 and not omit
        a+=200
    return a,b,c,s,omit,large,p,r


def install():
    bounds,_,_=base.setup()
    m.core.allowed=allowed
    m.six.positions=positions
    m.six.cell=cell
    m.t.envelope=envelope
    return bounds


def cases():
    return product(("3BS0","3CS0"),(0,2),(2,4,6),(0,4,10))


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)=={f"{q}{i}/{r}" for tag,q,i,r in cases()}
    for tag,q,i,r in cases():yield (tag,q,i,r),data[f"{q}{i}/{r}"]


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    bounds=install()
    print("case quarter280 eighth336 residue420 tests base singleton intersection margin")
    for args,cert in weights():
        result=compare(code_for(*args),cert,bounds)
        print(*args,*result,flush=True)
        assert result[2]==0 and result[-1]>0
