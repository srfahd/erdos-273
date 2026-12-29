"""Recompute the profiles and the orientation and location counts."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import gcd
import gzip
import json

if __package__:
    from . import check
else:
    import check
from even210 import audit as base

if not __debug__:
    raise RuntimeError("Enable assertions")


def partition():
    base.partition()
    split=Counter()
    for s,h,p,j,z in product(range(2),range(2),range(2),range(2),range(3)):
        bits=f"{s}{h}{p}"
        tag=bits if bits!="111" else ("C" if j else ("R" if not z else "X"))
        split[tag]+=1
    assert set(split)==set(check.tags)
    assert sum(split.values())==48
    print("relative cases",sorted(split.items()))


def directions(cut,code):
    tag=code[-1]
    s,h,p=map(int,tag if tag[0].isnumeric() else "111")
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2*s),60:(4,2*h),70:(2,0),
            88:(2,0),100:(4,2*p)}
    zones={30:{0},42:{4},60:{0},66:{4},126:{4},150:{0},210:{4}}
    if tag in ("C","R","X"):
        binary[250]=(2,int(tag=="C"))
    if tag=="R":zones[270]={0}
    if tag=="X":zones[270]=set(range(6))-{0}
    if cut=="LSX":zones.update({108:{0,4},162:{3,5}})
    if cut.endswith("S"):zones[486]={3,5}
    if cut.endswith(("B","O")):zones[96 if cut[-1]=="B" else 192]={0,4,int(cut[0])}
    if cut.endswith("D"):binary[256]=(2,0)
    labels=set(check.core.mixed)|set(check.core.domain(cut)[0][1])
    assert (set(binary)|set(zones))<=labels
    total=0
    for m in labels:
        d,r=binary.get(m,(1,0))
        choices=zones.get(m,range(6))
        g=gcd(m,144)
        expected={i%g for i in range(r,144,d) if i%6 in choices}
        assert expected=={i for i in range(g) if check.core.allowed(m,i,code,None,cut)}
        total+=g
    return total


@cache
def counts(z,t,j,tag):
    s,h,p=map(int,tag if tag[0].isnumeric() else "111")
    dest={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2*s,0),42:(0,1),
          60:(2*h,0),66:(0,1),100:(2*p,0),126:(0,1),150:(0,0)}
    if tag in ("R","X"):dest[250]=(0,0)
    if tag=="R":dest[270]=(0,0)
    active={m for m,(x,y) in dest.items()
            if (2*t-x)%gcd(m,32)==0 and (3*j+z-y)%gcd(m,27)==0}
    low=[gcd(385**3,m) for m in active]
    assert set(low)<={5,25,125,7,11}
    row=sum(1000//w for w in low if w%5==0),low.count(7),low.count(11)
    assert row==check.prev.position(z,t,j,0,(tag,))
    return row


@cache
def direct(z,caps,entry,union):
    a,b,c=entry
    d,e,f=(Q(x,1000) for x in caps)
    v,r,s=(1/(p*(1-x)) for p,x in zip((5,7,11),(d,e,f)))
    U=min(Q(1),max(v,(1-Q(a,1000))/(1-d)))
    V=min(Q(1),r*(7-b))
    W=min(Q(1),s*(11-c))
    Y=min(Q(1),r*(7-b-z))
    def w(i):
        slack=max(0,d-Q(a+160*i,1000))
        return max(v/5,v-slack/(1-d))
    assert 0<w(0)<=w(1)<=v<=U and r<=Y<=V and s<=W
    T=min(U,2*v) if union else w(0)+w(1)
    J=T*(V-Y)
    widths=[]
    for i,j,k in product(range(2),repeat=3):
        q=Q(1)
        if not (i or j) and (1-v)*(1-r) and (union or s<1):
            signed=(U-v)*(Y-r)+(U-v-T)*(V-Y)
            q=max(Q(),signed)/((1-v)*(1-r))
        else:
            if not i and v<1:q*=(U-v)/(1-v)
            if not j and r<1:q*=(V-r)/(1-r)
        if not k and s<1:q*=(W-s)/(1-s)
        widths.append(q)
    pure=(U*V-J)*W
    credit=Q()
    if z and not union:
        Z=min(Q(1),r*(5-b))
        credit=(1-W)*(U*(1-V)+w(0)*(Y-Z)+w(1)*(V-Y))
    row=1-U,tuple(widths),pure,credit
    assert check.d.six.cell(z,caps,a,b,c)==row
    return row


def mean(v):
    return sum(v,Q())/len(v)


@cache
def compare(z,l,u,caps,code,union):
    H,W,P,C=check.lost.envelope(z,l,u,caps,code)
    if z>=3:
        assert not W and not P and not C and not any(H[0]+H[1])
        return
    rows=[[direct(z,caps,counts(z,t,j,code[-1]),union)
           for t in range(u,16,2**(l-1))] for j in range(9)]
    d=code[5+z]
    def lift(v):
        return sorted(list(v)*9)
    for a in range(l,5):
        size=2**(5-a)
        band=slice(size//2,size) if a<4 else slice(0,1)
        seq=lift(mean(sorted(x[0] for x in row)[band]) for row in rows)
        assert H[0][a-1]==seq[0]
        assert H[1][a-1]==mean(seq[27:81-d])
        for i,bits in enumerate(check.d.six.bits3):
            seq=lift(mean(sorted((x[1][i] for x in row),reverse=True)[band]) for row in rows)
            assert W[bits,a,False]==seq[-1]
            assert W[bits,a,True]==mean(seq[d:54])
    for a in range(1,5):
        n=1 if a==4 else 2**(5-max(a,l))
        seq=lift(mean(sorted((x[2] for x in row),reverse=True)[:n]) for row in rows)
        assert P[a,False]==seq[-1] and P[a,True]==mean(seq[d:])
    seq=lift(sum(x[3] for x in row) for row in rows)
    assert C==sum(seq[:81-d])/7776


def strips(k,code,cut):
    _,z,l,u,d,e,f,order=k
    if z!=1:return
    _,_,(plus,plain)=check.core.request(k,code,cut)
    cap=Q(200,1000-d)
    both=[]
    for q in range(u,8,2**(l-1)):
        mass=1-direct(z,(d,e,f),counts(z,q,0,code[-1]),True)[0]
        marked=min(2*cap,mass)
        both.append((marked,mass-marked))
    for a in range(l,5):
        seq=sorted(both,reverse=True)
        n=2**(4-a)
        p,q=map(mean,zip(*seq[n//2:n]))
        assert all(r[a-1]==1-p for r in plus)
        assert all(r[a-1]==q for r in plain)


def run():
    partition()
    manifest=check.manifest()
    kinds={c:k for k,c,t in manifest}
    print("placements",[(k,c,base.check.counts[c]) for c,k in kinds.items()])
    fees=sum(base.diagram(c) for c in kinds)
    expected={}
    records=Counter()
    masks=0
    active=None
    for (kind,cut,tag),path in manifest.items():
        union=kind=="union"
        if union!=active:
            check.install(union)
            active=union
        code=check.code_for(cut,tag)
        masks+=directions(cut,code)
        with gzip.open(path) as stream:
            cert=json.load(stream)
        records.update(k[0] for k,v in cert)
        keys=[key for key,w in cert if key[0]=="p"]
        for k in keys:
            _,z,l,u,d,e,f,order=k
            compare(z,l,u,(d,e,f),code,union)
            if union:strips(k,code,cut)
        expected[kind,cut,tag]=len(keys)
    print("fees",fees,"residues",masks,"profiles",compare.cache_info().currsize)
    print("files",len(set(manifest.values())),"comparisons",len(expected),"records",sorted(records.items()))
    for mode in ("fast","signed"):
        path=check.here/(mode+".txt")
        header,*rows=path.read_text().splitlines()
        assert header=="kind cut case tests base credit margin"
        data=[r.split() for r in rows]
        assert list(expected)==[(k,c,t) for k,c,t,*_ in data]
        for k,c,t,n,b,e,r in data:
            assert expected[k,c,t]==int(n)
            assert int(b)+int(e)==int(r)>0
        for c in kinds:
            print(mode,c,*min((int(r[-1]),r[2]) for r in data if r[1]==c))
    print("PASS")


if __name__=="__main__":
    run()
