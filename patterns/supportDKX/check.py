"""Support restrictions when 180 is in the progression of 30."""
from functools import cache
from pathlib import Path
from math import gcd,isqrt
from fractions import Fraction as Q
import sys
import gzip
import json
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from digitX import check as dg
from small280V import check as base
from moreRightFV.support import minimal
core,cut,t,source=dg.core,dg.cut,dg.t,dg.source
price,cell=dg.price,dg.cell
cases=tuple(k+h+s for k in ("0XL0","0XL2","3XL0") for h in "01"
            for s in ("37" if k+h=="3XL01" else "9"))


def code_for(tag):
    assert tag in cases
    code=dg.code_for(tag[:5]+"D3F")
    return (*code[:21],int(tag[5]),*code[22:])


def position(z,t,j,k,params):
    a,b,c,omit,s=dg.position(z,t,j,k,params)
    assert not s
    if params[7]==7:
        assert params[5]=="I"
        c+=int(t%16==7)-int(t%16==3)
    return a,b,c,omit


def allowed(n,a,code,v,c):
    if n==352 and code[21]==7:return a%16==14
    return dg.allowed(n,a,code,v,c)


def clip(z,l,u):return z==0 and l==4 and u==3


def request(key,code,cut):
    w,fixed,original=dg.request(key,code,cut)
    if clip(*key[1:4]):
        assert not w
        return 88,(10,30,240,60,100,150,250),original
    return w,fixed,original


@cache
def factors(z,l,u,caps,code):
    b,h,p=base.factors(z,l,u,caps,code)
    if not clip(z,l,u):return b,h,p
    d=caps[0]
    assert d<800
    ns={}
    for (bits,k,outer),v in h.items():
        i,j,q=bits
        if not i:assert v==0
        ns[bits,k,outer]=v if i else -Q(88,800-d)*h[(1,j,q),k,outer]
    return b,ns,p


def install():
    dg.install()
    dg.prev.prev.prev.m.six.positions=position
    core.allowed=allowed
    core.request=request
    core.factors=factors


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)=={k[:5] for k in cases}|{"3XL017"}
    for tag in cases:yield tag,data.get(tag,data[tag[:5]])


# These labels have prescribed physical roles or tag-dependent addresses.
skip={10,22,28,30,40,42,60,66,70,88,100,112,126,150,180,198,210,240,250,
      270,280,330,336,352,378,396,420,462}


def run(bounds):
    print("case tests base least-absence")
    initial={}
    possible={}
    mandatory=None
    for tag,cert in weights():
        code=code_for(tag)
        keys=[(k,v) for k,v in cert if k[0]=="p"]
        jobs={r:price(r) for r in {request(k,code,cut) for k,v in keys}}
        credit=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
                   for (_,z,l,u,d,e,f,order),v in keys)
        needed=set()
        def report(prices,w,gap):
            gap+=credit
            assert gap<0
            gains={}
            for n,f in sorted(prices.items()):
                if n in skip:continue
                g=gcd(n,144)
                A={r for r in range(g) if allowed(n,r,code,None,cut)}
                assert initial.setdefault(n,A)==A
                M=max(f[r] for r in A)
                assert all(f[r]>=0 for r in A)
                B={r for r in A if (M-f[r])+core.S*gap<=0}
                assert B
                if M+core.S*gap>0:
                    needed.add(n)
                    gains[n]=gap+Q(M,core.S)
                possible.setdefault(n,set()).update(B)
            print(tag,len(keys),gap*10**15//w,min(gains.values())*10**15//w,flush=True)
        core.check(code,cut,None,cert,bounds,jobs,report=report)
        mandatory=needed if mandatory is None else mandatory&needed
    print("m divisor allowed residues")
    for n,B in sorted(possible.items()):
        if B==initial[n]:continue
        assert n in mandatory
        assert n in core.mixed or n in core.domain(cut)[0][1]
        assert all((n+1)%k for k in range(2,isqrt(n+1)+1))
        d,R=minimal(B,gcd(n,144))
        print(n,d,*R)
    print("PASS")


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    run(bounds)
