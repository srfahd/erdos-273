"""Recompute the two-event inequalities and projected residues."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import gcd

if __package__:
    from . import check
else:
    import check
from even210 import audit as base

if not __debug__:
    raise RuntimeError("Enable assertions")


def supports(tag):
    cut=check.cut
    total=base.supports(cut,tag)
    code=check.prev.code_for(tag)
    labels=set(check.core.mixed)|set(check.core.domain(cut)[0][1])
    assert {126,150,210}<=labels
    for m in labels:
        g=gcd(m,144)
        actual={r for r in range(g) if check.core.allowed(m,r,code,None,cut)}
        if m in (150,210):
            expected={r%g for r in range(144)
                      if r%2==0 and r%3==int(m==210)}
        else:
            expected={r for r in range(g) if check.prev.allowed(m,r,code,None,cut)}
        assert actual==expected
    return total


@cache
def direct(z,caps,entry):
    a,b,c=entry
    a+=40*(z==0)
    d,e,f=(Q(x,1000) for x in caps)
    v,r,s=(1/(p*(1-x)) for p,x in zip((5,7,11),(d,e,f)))
    U=min(Q(1),max(v,(1-Q(a,1000))/(1-d)))
    V=min(Q(1),r*(7-b))
    Y=min(Q(1),r*(6-b))
    W=min(Q(1),s*(11-c))
    def event(i):
        slack=max(0,d-Q(a+160*i,1000))
        return max(v/5,v-slack/(1-d))
    assert 0<event(0)<=event(1)<=v<=U and r<=Y<=V and s<=W
    assert b<=2 and min(Q(1),r*(5-b))<=2*Y-V
    delta=(event(0)+z*event(1))*(V-Y)
    widths={}
    for i,j,k in product(range(2),repeat=3):
        q=Q(1)
        if not (i or j) and (1-v)*(1-r)*(1-s):
            signed=(U-v)*(V-r)-delta
            q=max(Q(),signed)/((1-v)*(1-r))
        else:
            if not i and v<1:q*=(U-v)/(1-v)
            if not j and r<1:q*=(V-r)/(1-r)
        if not k and s<1:q*=(W-s)/(1-s)
        widths[i,j,k]=q
    return 1-U,widths,(U*V-delta)*W


@cache
def compare(z,l,u,caps,tag):
    if z>=3:
        return base.compare(z,l,u,caps,tag)
    code=check.prev.code_for(tag)
    H,W,P=check.factors(z,l,u,caps,code)
    row=[direct(z,caps,base.physical(tag,z,q)) for q in range(u,8,2**(l-1))]
    def mean(v):
        return sum(v,Q())/len(v)
    def band(seq,a):
        n=2**(4-a)
        return mean(seq[n//2:n])
    for a in range(l,5):
        h=band(sorted(r[0] for r in row),a)
        assert H[0][a-1]==H[1][a-1]==h
        for bits in row[0][1]:
            high=band(sorted((r[1][bits] for r in row),reverse=True),a)
            assert W[bits,a,False]==W[bits,a,True]==high
    if l==4:assert H[0][2]==H[0][3]
    for a in range(1,5):
        pure=mean(sorted((x[2] for x in row),reverse=True)[:2**(4-max(a,l))])
        assert P[a,False]==P[a,True]==pure


def run():
    base.partition()
    expected={}
    records=Counter()
    masks=0
    fees=base.diagram(check.cut)
    certs=check.certs()
    for tag in check.tags:
        masks+=supports(tag)
        cert=certs[tag]
        records.update(k[0] for k,v in cert)
        keys=[key for key,w in cert if key[0]=="p"]
        for _,z,l,u,d,e,f,order in keys:
            compare(z,l,u,(d,e,f),tag)
        expected[check.cut,tag]=len(keys)
    print("fees",fees,"residues",masks,"profiles",compare.cache_info().currsize)
    print("comparisons",len(expected),"records",sorted(records.items()))
    for mode in ("fast","signed"):
        path=check.here/(mode+".txt")
        header,*rows=path.read_text().splitlines()
        assert header=="geometry case tests margin"
        data=[r.split() for r in rows]
        assert list(expected)==[(c,t) for c,t,n,r in data]
        assert all(expected[c,t]==int(n) and int(r)<0 for c,t,n,r in data)
        print(mode,"maximum",*max((int(r),c,t) for c,t,n,r in data))
    print("PASS")


if __name__=="__main__":
    run()
