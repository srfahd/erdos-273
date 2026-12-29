"""Reconstruct the physical coefficients, diagrams and nominal projections."""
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
from routes389.audit import T,zone

if not __debug__:
    raise RuntimeError("Enable assertions")


def partition():
    totals=Counter()
    for a,b,c,u,v,r in product(*(5*[check.sites]),(0,3)):
        if b<2:
            cut=str(b)+(str(c) if c<2 else "S")
        elif a<2:
            cut="LSX"
        elif a!=b:
            cut=f"{a}{b}X"
        else:
            suffix="B" if u==a or u<2 else ("O" if v!=u else ("D" if not r else "T"))
            cut=f"{a}{b}{c}"+(suffix if c else "")
        assert cut==check.geometry_for(a,b,c,u,v,r)
        totals[cut]+=1
    assert totals==check.counts and sum(totals.values())==2048 and len(totals)==35
    orientations=Counter()
    for q,s,h,p in product(range(2),range(4),range(2),range(2)):
        shift,=[x for x in range(4) if (x+q)%2==0 and (x+s)%4<2]
        orientations[f"{(s+shift)%4}{(h+shift)%2}{(p+shift)%2}"]+=1
    assert set(orientations)==set(check.tags) and set(orientations.values())=={4}
    print("geometries",len(totals),"placements",sum(totals.values()),"orientations",len(orientations))


def diagram(cut):
    deleted={}
    if cut[0] in "35":
        deleted.update({108:int(cut[0]),162:int(cut[1])})
        if cut[2]!="X":deleted[486]=int(cut[2])
    if cut[0] in "01":
        deleted[162]=int(cut[0])
        if cut[1]!="S":deleted[486]=int(cut[1])
    columns={}
    if cut[-1] in "ODT":
        opposite=8-int(cut[0])
        columns[96]=opposite
        if cut[-1] in "DT":columns[192]=opposite
        if cut.endswith("T"):columns[256]=None
    fees_checked=0
    for z in check.sites:
        loss=sum(243//gcd(243,m) for m,d in deleted.items() if z==d)
        if z<2:
            rows=[128]*(81-loss)
        else:
            widths=([48]*27+[16]*27) if z==3 else [48]*54
            drop=sum(256//gcd(256,m) for m,d in columns.items() if d is None or d==z)
            rows=[w-drop for w in widths[loss:]]
        for level in range(1,5 if z<2 else 2):
            for u in range(2**(level-1)):
                shape,fees=check.geometry(z,level,u,cut)
                assert shape==(tuple(w//2**(level-1) for w in rows),5)
                assert {96,108,162,192,256,486}-set(fees)==set(columns)|set(deleted)
                if z<2:
                    hist=check.core.histogram(shape,check.core.A,check.core.J)
                    assert all(i>=level and j>=1 for i,j in hist)
                    assert {x%16 for x in check.core.grid(z,level,u)}==set(range(2*u,16,2**level))
                for m,fee in fees.items():
                    if z>=3 and cut[0] not in "35":
                        n=max(Counter(x%gcd(m,144) for x in T if zone(x)==z).values())
                        d=lcm(m,144)
                    else:
                        n=sum(min(w,256//gcd(256,m)) for w in shape[0][:243//gcd(243,m)])
                        d=lcm(m,256*243)
                    assert fee==(n*10**16+d-1)//d,(cut,z,level,u,m)
                    fees_checked+=1
    return fees_checked


def supports(cut,tag):
    code=check.code_for(tag)
    s,h,p=map(int,tag)
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2*s),60:(4,2*h),70:(2,0),
            88:(2,0),100:(4,2*p),210:(2,1)}
    zones={30:{0},42:{4},60:{0},66:{4}}
    if cut=="LSX":
        zones.update({108:{0,4},162:{3,5}})
    if cut.endswith("S"):
        zones[486]={3,5}
    if cut.endswith(("B","O")):
        zones[96 if cut[-1]=="B" else 192]={0,4,int(cut[0])}
    if cut.endswith("D"):binary[256]=(2,0)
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
    s,h,p=map(int,tag)
    points={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2*s,0),42:(0,1),
            60:(2*h,0),66:(0,1),70:(0,0),100:(2*p,0)}
    active={m for m,(x,y) in points.items()
            if (2*q-x)%gcd(m,16)==0 and (z-y)%gcd(m,3)==0}
    assert 70 in active
    low=[gcd(m,385**3) for m in active-{70}]
    row=sum(1000//w for w in low if w%5==0),low.count(7),low.count(11)
    assert row==check.positions(z,q,(s,h,p))
    return row


@cache
def direct(caps,entry):
    a,b,c=entry
    d,e,f=(Q(x,1000) for x in caps)
    v,r,s=(1/(p*(1-x)) for p,x in zip((5,7,11),(d,e,f)))
    U=min(Q(1),max(v,(1-Q(a,1000))/(1-d)))
    V=min(Q(1),r*(7-b))
    Y=min(Q(1),r*(6-b))
    W=min(Q(1),s*(11-c))
    w=max(v/5,v-max(0,d-Q(a,1000))/(1-d))
    assert 0<w<=v<=U and r<=Y<=V and s<=W
    widths={}
    for i,j,k in product(range(2),repeat=3):
        q=Q(1)
        if not (i or j) and (1-v)*(1-r)*(1-s):
            signed=(U-v)*(Y-r)+(U-v-w)*(V-Y)
            q=max(Q(),signed)/((1-v)*(1-r))
        else:
            if not i and v<1:q*=(U-v)/(1-v)
            if not j and r<1:q*=(V-r)/(1-r)
        if not k and s<1:q*=(W-s)/(1-s)
        widths[i,j,k]=q
    return 1-U,widths,((U-w)*V+w*Y)*W


@cache
def compare(z,l,u,caps,tag):
    code=check.code_for(tag)
    H,W,P=check.factors(z,l,u,caps,code)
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
    expected={}
    records=Counter()
    masks=fees=0
    for cut in check.cuts:
        fees+=diagram(cut)
        certs=json.load(gzip.open(check.source(cut)))
        for tag in check.tags:
            masks+=supports(cut,tag)
            cert=certs[tag]
            records.update(k[0] for k,v in cert)
            keys=[key for key,w in cert if key[0]=="p"]
            for _,z,l,u,d,e,f,order in keys:
                compare(z,l,u,(d,e,f),tag)
            expected[cut,tag]=len(keys)
    print("fees",fees,"residues",masks,"profiles",compare.cache_info().currsize)
    print("comparisons",len(expected),"records",sorted(records.items()))
    for mode in ("fast","signed"):
        path=check.here/(mode+".txt")
        header,*rows=path.read_text().splitlines()
        assert header=="geometry case tests margin"
        data=[r.split() for r in rows]
        assert list(expected)==[(c,t) for c,t,n,r in data]
        assert all(expected[c,t]==int(n) and int(r)>0 for c,t,n,r in data)
        print(mode,"minimum",*min((int(r),c,t) for c,t,n,r in data))
    print("PASS")


if __name__=="__main__":
    run()
