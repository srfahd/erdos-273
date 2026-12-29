"""Fixed weights with the third of 126 and the marks at 280 and 420."""
from fractions import Fraction as Q
from functools import cache
from pathlib import Path
import sys

if __package__:
    from . import check
else:
    import check

if not __debug__:
    raise RuntimeError("Enable assertions")

prev=check.prev


def position(z,t,j,k,params):
    L,b,(c,e)=prev.position(z,t,j,k,params)
    n=1+e+(t%4==0)+(z==1 and t%2==0)
    b+=int(z==1 and j%3==0)
    return L,b,(c,min(n,6-b))


@cache
def cell(z,caps,a,b,pair):
    c,n=pair
    assert 1<=n<=4 and b+n<=6
    d,e,f=(Q(x,1000) for x in caps)
    v,r,s=(1/(p*(1-x)) for p,x in zip((5,7,11),(d,e,f)))
    U=min(Q(1),max(v,(1-Q(a,1000))/(1-d)))
    V=min(Q(1),r*(7-b))
    Y=min(Q(1),r*(6-b))
    W=min(Q(1),s*(11-c))
    widths=[max(v/5,v-max(0,d-Q(a,1000)-i*Q(4,25))/(1-d)) for i in range(n)]
    assert n*(V-Y)<=V-r and max(widths)<=v<=U
    gain=sum(widths)*(V-Y)
    high=[]
    for i,j,k in prev.b.prev.prev.bits3:
        q=Q(1)
        if not (i or j) and (1-v)*(1-r)*(1-s):
            q=max(Q(),(U-v)*(V-r)-gain)/((1-v)*(1-r))
        else:
            if not i and v<1:q*=(U-v)/(1-v)
            if not j and r<1:q*=(V-r)/(1-r)
        if not k and s<1:q*=(W-s)/(1-s)
        high.append(q)
    result=1-U,tuple(high),(U*V-gain)*W,Q()
    if n<=2:
        ref=prev.base.single(0,caps,a,b,c,n-1,0)
        assert tuple(ref[1])==result[1] and ref[0]==result[0] and ref[2:]==result[2:]
    return result


if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    prev.here=check.here
    prev.core.tables(note)
    prev.install()
    prev.core.allowed=check.allowed
    prev.b.positions=position
    prev.b.prev.prev.cell=cell
    bounds=prev.core.revised(note,update)
    print("case tests averages base credit margin")
    for tag in check.tags:
        print(*prev.test(tag,bounds),flush=True)
