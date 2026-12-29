"""Projection, physical lengths and local integral checks for the pilots."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import gcd,isqrt
import gzip
import json

if __package__:
    from . import check
else:
    import check

if not __debug__:
    raise RuntimeError("Enable assertions")


def addresses(code,k):
    h=int(code[-1][1])
    # Residues on axes 2 and 3, not on the low primes.
    return {10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),
            60:(2*h,0),66:(0,1),70:(0,0),88:(6,0),100:(2,0),112:(0,0),
            126:(0,1),150:(0,0),180:(2*(1-h),3),198:(0,4),
            210:(0,1),240:(2*code[7],0),250:(0,0),270:(0,h),
            280:(4,0),330:(0,1),336:(8,1),352:(6,0),378:(0,1+3*k),
            396:(2,7),420:(2,1)}


def supports(code):
    n=0
    positions=addresses(code,0)
    labels=set(check.core.mixed)|set(check.core.domain("555T")[0][1])
    assert set(positions)<=labels
    for m in labels:
        g=gcd(m,144)
        allowed={r for r in range(g) if check.allowed(m,r,code,None,check.cut)}
        if m not in positions:
            assert allowed==set(range(g))
            continue
        assert all((m+1)%d for d in range(2,isqrt(m+1)+1))
        for k in range(9):
            x,y=addresses(code,k)[m]
            crt={i%g for i in range(864)
                 if (i-x)%gcd(m,32)==0 and (i-y)%gcd(m,27)==0}
            assert len(crt)==1 and crt<=allowed
            n+=1
    return n


@cache
def physical(z,t,j,k,code):
    active={m for m,(x,y) in addresses(code,k).items()
            if (2*t-x)%gcd(m,32)==0 and (3*j+z-y)%gcd(m,27)==0}
    assert (70 in active) and (210 in active)==(z==1)
    assert (330 in active)==(z==1)
    assert len(active & {280,420})<=1
    p=int(bool(active & {280,420}) and code[8])
    uses=active-{70,210,280,330,420}
    if not code[9]:uses.discard(240)
    low=[gcd(m,385**3) for m in uses]
    assert set(low)<={5,25,125,7,11}
    row=sum(1000//w for w in low if w%5==0),low.count(7),low.count(11),p
    assert row==check.position(z,t,j,k,code[7:])
    if z==1:
        assert row[0]==check.prev.position(z,t,j,k,code)[0]
    return row


@cache
def local(z,caps,entry):
    a,b,c,p=entry
    d,e,f=[Q(w,1000) for w in caps]
    v,r,s=(1/(g*(1-x)) for g,x in zip((5,7,11),(d,e,f)))
    U=min(Q(1),5*v*(1-Q(min(a,800),1000)))
    def B(i):
        return max(Q(),1-r*(7-b-i))
    def C(i):
        return max(Q(),1-s*(11-c-i))
    w=max(v/5,v-max(0,d-Q(a,1000))/(1-d))
    w2=max(v/5,v-max(0,d-Q(a+160,1000))/(1-d))
    targets=[min(U,2*v) if z else w]
    if p:targets.append(w if z else w2)
    D,F=B(1)-B(0),C(z)-C(0)
    alpha=1-v,1-r,1-s
    def raw(i,j,k,pure=False):
        if not pure and not all(alpha):
            x=Q(1)
            for bit,g,h in zip((i,j,k),alpha,(1-U,B(0),C(0))):
                if not bit and g:x*=1-h/g
            return x
        X,Y,Z=(U,1-B(0),1-C(0)) if pure else (
            1-v if i else U-v,1-r if j else 1-r-B(0),1-s if k else 1-s-C(0))
        delta=0 if i or j else D
        extra=0 if i or k else F
        terms=[(Y-len(targets)*delta,Q())]+[(delta,t) for t in targets]
        pairs=[(Z-extra,Q()),(extra,v)]
        amount=sum(y*q*(X-max(t,u)) for y,t in terms for q,u in pairs)
        return amount if pure else max(Q(),amount)/(alpha[0]*alpha[1]*alpha[2])
    bits=tuple(product(range(2),repeat=3))
    high=tuple(raw(*k) for k in bits)
    pure=raw(0,0,0,True)
    breaks=sorted({Q(),v,U,*targets})
    charge=Q(max(0,a-1000),1000-caps[0])
    for lo,hi in zip(breaks,breaks[1:]):
        n=sum(lo<t for t in targets)
        h=int(z==1 and lo<v)
        charge+=(hi-lo)*(C(0)*B(n)+B(0)*(C(h)-C(0)))
    assert check.cell(z,caps,*entry)==(1-U,high,pure,charge)
    return charge


def run():
    check.install()
    records=[]
    n=0
    for tag in check.tags:
        code=check.code_for(tag)
        n+=supports(code)
        cert=json.load(gzip.open(check.here/(tag+".gz")))
        keys=[(k,v) for k,v in cert if k[0]=="p"]
        credit=Q()
        for key,v in keys:
            _,z,l,u,d,e,f,order=key
            if z>=3:continue
            profiles=set()
            for k in range(9):
                profile=tuple(tuple(physical(z,t,j,k,code)
                                    for t in range(u,16,2**(l-1))) for j in range(9))
                profiles.add(tuple(sorted(profile)))
            reps=(0,1,2,3) if code[-1]=="111B" else (0,1,2)
            assert profiles=={tuple(sorted(tuple(physical(z,t,j,k,code)
                         for t in range(u,16,2**(l-1))) for j in range(9))) for k in reps}
            credit+=v*min(sum(local(z,(d,e,f),entry)
                         for row in profile for entry in row)/864 for profile in profiles)
        weight=sum(v for k,v in keys)
        row=tag,len(keys),credit*10**15//weight
        print(*row)
        records.append(row)
    print("projected placements",n,"local profiles",local.cache_info().currsize)
    for mode in ("fast","signed"):
        path=check.here/(mode+".txt")
        rows=[s.split() for s in path.read_text().splitlines()[1:]]
        assert records==[(tag,int(n),int(v)) for tag,n,b,v,r in rows]
        assert all(int(b)+int(v)==int(r) for tag,n,b,v,r in rows)
        print(mode,"signs","".join("+" if int(r)>0 else "-" for tag,n,b,v,r in rows))
    print("PASS")


if __name__=="__main__":
    run()
