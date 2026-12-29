"""Independent rank coefficients for the shortened traces of 150 and 210."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import gcd,lcm
from pathlib import Path
import gzip
import json

if __package__:
    from . import check
else:
    import check
from even210.audit import diagram,partition

if not __debug__:
    raise RuntimeError("Enable assertions")


def supports(cut,tag):
    code=check.code_for(tag)
    s,h,p=map(int,tag[:3])
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2*s),60:(4,2*h),70:(2,0),
            88:(2,0),100:(4,2*p)}
    zones={30:{0},42:{4},60:{0},66:{4},210:{4},150:{0}}
    labels=set(check.core.mixed)|set(check.core.domain(cut)[0][1])
    assert (set(binary)|set(zones))<=labels
    total=0
    for m in labels:
        d,r=binary.get(m,(1,0))
        choices=zones.get(m,range(6))
        g=gcd(m,144)
        expected={i%g for i in range(r,144,d) if i%6 in choices}
        assert expected=={i for i in range(g) if check.allowed(m,i,code,None,cut)}
        total+=g
    return total


@cache
def physical(tag,z,q):
    s,h,p=map(int,tag[:3])
    points={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2*s,0),42:(0,1),
            60:(2*h,0),66:(0,1),70:(0,0),100:(2*p,0)}
    if not check.dual:
        points[150]=(0,0)
        points[840]=(2*int(tag[-1]),1)  # Auxiliary 210 on one quarter.
    active={m for m,(x,y) in points.items()
            if (2*q-x)%gcd(m,16)==0 and (z-y)%gcd(m,3)==0}
    assert 70 in active
    low=[gcd(m,385**3) for m in active-{70,840}]
    row=sum(1000//w for w in low if w%5==0),low.count(7),low.count(11)
    a,b,(c,t)=check.position(z,q,0,0,check.code_for(tag)[7:])
    assert row==(a,b,c) and t==int(840 in active)
    return row+(t,)


@cache
def direct(caps,entry):
    a,b,c,extra=entry
    d,e,f=(Q(x,1000) for x in caps)
    v,r,s=(1/(p*(1-x)) for p,x in zip((5,7,11),(d,e,f)))
    U=min(Q(1),max(v,(1-Q(a,1000))/(1-d)))
    V=min(Q(1),r*(7-b))
    Y=min(Q(1),r*(6-b))
    W=min(Q(1),s*(11-c))
    w=max(v/5,v-max(0,d-Q(a,1000))/(1-d))
    assert 0<w<=v<=U and r<=Y<=V and s<=W
    w2=max(v/5,v-max(0,d-Q(a,1000)-Q(4,25))/(1-d))
    assert 0<w<=w2<=v
    # In region 1 at most two ordinary conditions precede the two at 7.
    assert 2*(V-Y)<=V-r or not extra
    gain=(w+extra*w2)*(V-Y)
    widths={}
    for i,j,k in product(range(2),repeat=3):
        q=Q(1)
        if not (i or j) and (1-v)*(1-r)*(1-s):
            signed=(U-v)*(V-r)-gain
            q=max(Q(),signed)/((1-v)*(1-r))
        else:
            if not i and v<1:q*=(U-v)/(1-v)
            if not j and r<1:q*=(V-r)/(1-r)
        if not k and s<1:q*=(W-s)/(1-s)
        widths[i,j,k]=q
    return 1-U,widths,(U*V-gain)*W


@cache
def compare(z,l,u,caps,tag):
    code=check.code_for(tag)
    H,W,P,C=check.b.envelope(z,l,u,caps,code)
    assert C==0
    if z>=3:
        assert not W and not P and not any(H[0]+H[1])
        return
    row=[direct(caps,physical(tag,z,q)) for q in range(u,8,2**(l-1))]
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
    partition()
    cut=check.cut
    check.install()
    if check.dual:
        assert check.core.mixed[150]==(2,1,2,0,0)
        assert check.core.mixed[210]==check.core.mixed[420]==(2,1,1,1,0)
        choices=set()
        from itertools import combinations
        masks=list(combinations(range(4),2))
        for a,b in product(masks,repeat=2):
            for pair in (a,b):
                for l in range(1,5):
                    for u in range(2**(l-1)):
                        cells=range(u,8,2**(l-1))
                        assert sum(q%4 in pair for q in cells)<=min(4,len(cells))
            choices.update(f"{s}{h}{p}" for s,h,p in product(range(2),repeat=3))
        print("pairs of masks",len(masks)**2)
    else:
        assert check.core.mixed[150]==(1,1,2,0,0)
        assert check.core.mixed[210]==(3,1,1,1,0)
        choices=set()
        for side,h,p,lift in product(range(4),range(2),range(2),range(4)):
            s=side%2
            q=s if lift==side else s+2 if lift%2==s else 1-s
            assert (q==s)==(lift==side) and q%2==lift%2
            choices.add(f"{s}{h}{p}{q}")
    assert choices==set(check.tags)
    print("relative positions",len(choices))
    expected={}
    records=Counter()
    masks=0
    fees=diagram(cut)
    for tag in check.tags:
        masks+=supports(cut,tag)
        cert=json.load(gzip.open(check.here/(tag+".gz")))
        records.update(k[0] for k,v in cert)
        code=check.code_for(tag)
        keys=[key for key,w in cert if key[0]=="p"]
        omissions=0
        for key in keys:
            _,z,l,u,a,b,c,order=key
            assert all(m in order for m in (150,210,420))
            q=None if check.dual else int(tag[3])
            omission,_=check.request(key,code,cut)
            assert omission==(q is not None and z==1 and not any(t%4==q for t in range(u,8,2**(l-1))))
            omissions+=omission
            compare(z,l,u,(a,b,c),tag)
        expected[tag]=len(keys),omissions
    print("fees",fees,"residues",masks,"profiles",compare.cache_info().currsize)
    print("comparisons",len(expected),"records",sorted(records.items()))
    for mode in ("fast","signed"):
        path=check.here/(("both-" if check.dual else "")+mode+".txt")
        header,*rows=path.read_text().splitlines()
        assert header=="case tests omissions base credit margin"
        data=[r.split() for r in rows]
        assert list(expected)==[r[0] for r in data]
        for tag,n,o,b,c,r in data:
            assert expected[tag]==(int(n),int(o))
            assert int(c)==0 and int(b)==int(r)>0
        print(mode,"minimum",*min((int(r[-1]),r[0]) for r in data))
    print("PASS")


if __name__=="__main__":
    run()
