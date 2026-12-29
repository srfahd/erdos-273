"""Exact sixteenth and eighth comparisons for Q0 with three target events."""

from functools import cache
from pathlib import Path
from itertools import product
from math import prod
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from q0333T import check as prev

first,end,core,n,Q = prev.first,prev.end,prev.core,prev.n,prev.Q
profiles = {
    "S":(16,9,"free"),
    **{f"A{slot}":(slot,9,"free") for slot in range(4)},
    "Bx":(4,8,"free"),
    **{f"B{u}":(4,u,"free") for u in range(5)}
}
bits3 = tuple(product(range(2),repeat=3))
cut = "333T"


def allowed(m,r,code,u,c):
    assert c == cut
    slot,eighth,at180 = code[-3:]
    if m == 352:
        return r%2==1 if slot==16 else r%16==2*(slot%8)
    if m == 336 and eighth == 8:
        return r%6 != 4
    if m == 336 and eighth < 8:
        return r%6 == 4 and (r//2)%8 == eighth
    if m == 180 and at180 != "free":
        if at180 == "99":
            return r%6!=0
        return r%6 == 0 and r%4 == 2*int(at180[0])
    if m in (330,378):
        return r%6 == 4
    if m in (396,420):
        return r%6 == 4 and r%4 == 2*int(m == 420)
    if m in (108,162,486,96,192,256):
        return prev.nominal(m,r,code[:7],None,c)
    return end.allowed(m,r,code[:-3],u,c)


def positions(z,t,j,k,params):
    slot,eighth,at180 = params
    q = t%8
    if at180 == "free":
        h,y = 9,9
    else:
        h,y = map(int,at180)
    L = (208 + 240*(z==0) + (40+200*z)*(q%2) + 200*(q%4==1)
         + 200*(z==0 and j==0) + 200*(z==0 and q%2==h and j%3==y))
    b = int(q%2==0) + z*(1+(j%3==0)+(j==k)+(q==eighth)) + (q==0)
    c = 1+z*(1+(j%3==1)+(q%2==0 and j%3==2))+(q%4==0)+(t==slot)
    return L,b,c,z*int(q%2==1)


@cache
def cell(z,caps,L,b,c,p,r=None):
    if r is None:
        r = z
    assert r in (0,1)
    d,e,f = caps
    v,x,y = (Q(1000,a*(1000-w)) for a,w in zip((5,7,11),caps))
    assert b<=6 and c+r<=10

    def loss(a,n,w):
        return Q(max(0,1000*n-a*w),a*(1000-w))

    def B(i):
        return loss(7,b+i,e)

    def W(i):
        return Q(200-min(160,max(0,d-L-160*(i-1))),1000-d)

    H = Q(max(0,min(800,L)-d),1000-d)
    V,C = B(0),loss(11,c,f)
    U = 1-H
    g = 1+z
    d1 = min(1-x,B(g))-V
    d2 = p*min(B(1)-V,1-x-V-d1)
    f1 = loss(11,c+r,f)-C
    assert 0<=d1 and 0<=d2 and 0<=f1
    J = W(1)*d1 + W(2)*d2
    K = v*f1
    cross = J*f1
    alpha = 1-v,1-x,1-y

    def high(bits):
        bw = tuple(a-h if not bit else a for bit,a,h in zip(bits,alpha,(H,V,C)))
        if not all(alpha):
            return prod((1 if bit or not a else (a-h)/a)
                        for bit,a,h in zip(bits,alpha,(H,V,C)))
        X,Y,Z = bw
        i,j,l = bits
        r = X*Y*Z
        if not i and not j:
            r -= J*Z
        if not i and not l:
            r -= K*Y
        if not any(bits):
            r += cross
        assert r <= X*Y*Z
        return max(Q(),r)/prod(alpha)

    pure = U*(1-V)*(1-C)-J*(1-C)-K*(1-V)+cross
    assert 0<=pure<=1

    # Mixed credit on the physical list, before sorting at 5.
    if z==1 and 2*x<=1:
        A = W(1)*(B(g+p)-V) + (W(2)-W(1))*(B(p)-V)
    else:
        A = sum(W(i)*(B(g+p-i+1)-B(g+p-i)) for i in range(1,g+p+1))
    credit = C*(U*V+A)+V*K+Q(max(0,L-1000),1000-d)
    return H,tuple(high(bits) for bits in bits3),pure,credit


def band(r,a):
    # First 2 entries both have rank at least 4. Bound by the larger.
    if a==4:
        return r[0]
    k = 2**(5-a)
    return sum(r[k//2:k],Q())/(k//2)


def one(z,l,u,caps,params,k):
    ts = range(u,16,2**(l-1))
    rows = [[cell(z,caps,*positions(z,t,j,k,params)) for t in ts] for j in range(9)]
    H = []
    for a in range(1,5):
        seq = sorted(core.band(sorted(v[0] for v in row)[::2],a) for row in rows)
        assert seq[0]==seq[2]
        H.append((seq[0],sum(seq[3:],Q())/6))
    W = {}
    for i,bits in enumerate(bits3):
        work = [sorted((r[1][i] for r in row),reverse=True) for row in rows]
        for a in range(l,5):
            vals = sorted(band(row,a) for row in work)
            W[bits,a,False] = vals[-1]
            W[bits,a,True] = sum(vals[:6],Q())/6
    pure = {}
    for a in range(1,5):
        size = 1 if a==4 else 2**(5-max(a,l))
        vals = [sum(sorted((r[2] for r in row),reverse=True)[:size],Q())/size for row in rows]
        pure[a,False] = max(vals)
        pure[a,True] = sum(vals,Q())/9
    credit = sum(r[3] for row in rows for r in row)/864
    return tuple(zip(*H)),W,pure,credit


@cache
def envelope(z,l,u,caps,code):
    if z>=3:
        return ((Q(),)*4,)*2,{},{},Q()
    choices = [one(z,l,u,caps,code[-3:],k) for k in (range(3) if z else (0,))]
    assert all(t[0] == choices[0][0] for t in choices)

    def maximum(i):
        return {key:max(t[i][key] for t in choices) for key in choices[0][i]}
    return choices[0][0],maximum(1),maximum(2),min(t[3] for t in choices)


def install():
    core.factors = lambda z,l,u,caps,code: envelope(z,l,u,caps,code)[:3]
    core.allowed = allowed
    core.request = first.request


def code_for(tag):
    return (1,0,1,1,0,0,0,1,1,1,5,"R",0,"Q0",*profiles[tag])


def verify(tag,bounds):
    code = code_for(tag)
    with gzip.open(here/(tag+".gz")) as stream:
        cert = json.load(stream)
    keys = [(k,v) for k,v in cert if k[0]=="p"]
    req = [first.request(k,code,cut) for k,v in keys]
    jobs = {k:first.price(k) for k in set(req)}
    count,old = core.check(code,cut,None,cert,bounds,jobs)
    weight = sum(v for k,v in keys)
    credit = sum(v*envelope(z,l,u,(d,e,f),code)[3]
                 for (_,z,l,u,d,e,f,order),v in keys)
    extra = credit*10**15//weight
    print(tag,count,sum(g for k,g in req),old,extra,old+extra,flush=True)
    assert old+extra > 0
    first.price.cache_clear()


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update = map(Path,sys.argv[1:3])
    core.tables(note)
    bounds = core.revised(note,update)
    install()
    assert set(profiles)=={p.stem for p in here.glob("*.gz")}
    print("case tests grouped base credit margin")
    for tag in profiles:
        verify(tag,bounds)
