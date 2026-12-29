"""Independent CRT, prefix, physical and compressed-coefficient checks."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import gcd, lcm, ceil
import gzip
import json

if __package__:
    from . import check
else:
    import check

if not __debug__:
    raise RuntimeError("Enable assertions")

core = check.core
bits = tuple(product(range(2),repeat=3))
P = (5,7,11)


def split():
    counts = Counter()
    for x in range(32):
        if x%2:
            counts["S"] += 1
            continue
        def perm(y):
            if y%2:
                return y
            # Interchange sibling eighths except in the quarter of 112.
            if y%8 == x%8 and x%8 and x&8:
                y ^= 8
            return y ^ (x&16)
        images = [perm(y) for y in range(32)]
        assert sorted(images)==list(range(32))
        for d in (2,4,8,16,32):
            for y in range(32):
                assert images[y]%d == images[y%d]%d
        assert perm(0)%16 == 0
        assert all(perm(y)%8 == y%8 for y in range(32))
        tag = "Q"+str(perm(x)//2)
        assert check.profiles[tag] == perm(x)//2
        counts[tag] += 1
    assert set(counts)==set(check.profiles)=={p.stem for p in check.here.glob("*.gz")}
    return counts


def addresses(code):
    # Projections of the mixed and pure labels. Discard the thirds of 126,
    # 198 and the ninth of 270 for the mixed comparison.
    binary = {10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),70:(2,0),
              88:(8,0),100:(4,2),112:(16,0),250:(2,0)}
    binary[352] = (2,1) if code[-1]==16 else (32,2*code[-1])
    region = {30:0,42:4,60:4,66:4,126:4,150:0,198:4,210:4,270:0}
    labels = set(core.mixed) | set(core.domain("333T")[0][1])
    assert not labels.intersection((96,108,162,192,256,486))
    assert set(binary) | set(region) <= labels
    count = 0
    for m in sorted(labels):
        g = gcd(144,m)
        d,a = binary.get(m,(1,0))
        expected = {x%g for x in range(a,288,d) if m not in region or x%6==region[m]}
        assert expected=={r for r in range(g) if core.allowed(m,r,code,None,"333T")}
        count += g
    return count


@cache
def geometry(z,l,u):
    shape,fees = core.geometry(z,l,u,"333T")
    if z>=3:
        assert l==1 and u==0
        expected = [47]*14+[15]*27 if z==3 else [35]*54
        assert shape==(tuple(expected),5)
        return
    x = range(2*u,256,2**l)
    y = range(z,243,3)
    assert shape==((len(x),)*len(y),5)
    assert {t%16 for t in x}=={t%16 for t in core.grid(z,l,u)}
    assert all(t%3==z for t in core.grid(z,l,u))
    assert len(core.grid(z,l,u))==3*len({t%16 for t in x})
    for m,fee in fees.items():
        def multiplicity(axis,N):
            return max(Counter(t%gcd(N,m) for t in axis).values())
        exact = Q(multiplicity(x,256)*multiplicity(y,243), lcm(m,256*243))
        assert fee == ceil(exact*10**16)
    hist = core.histogram(shape,core.A,core.J)
    assert all(a>=l and b>=1 for a,b in hist)
    assert {a for a,b in hist} == set(range(l,core.A+1))
    # Depth-4 blocks in the last binary rank must be compatible by prefix.
    for depth in (2,3,4):
        assert set(core.parts(z,depth)) == {t//2 for t in range(0,2**depth,2)}
        keep = {h for h in core.parts(z,depth) if (h-u)%2**(min(l,depth)-1)==0}
        assert keep=={(t//2)%(2**(depth-1)) for t in x}


@cache
def counts(z,t,j,slot):
    # Separate residues on the binary and ternary axes.
    dest = {10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),
            60:(2,1),66:(0,1),70:(0,0),88:(0,0),100:(2,0),112:(0,0),
            126:(0,1),150:(0,0),210:(0,1),250:(0,0),270:(0,0)}
    if slot<16:
        dest[352]=(2*slot,0)
    active = {m for m,(x,y) in dest.items()
              if (2*t-x)%gcd(m,32)==0 and (3*j+z-y)%gcd(m,27)==0}
    assert len(active & {70,210})==1+z
    individual = active - {70,210}
    low = [gcd(385**3,m) for m in individual]
    assert set(low)<={5,25,125,7,11}
    row = sum(1000//w for w in low if w%5==0),low.count(7),low.count(11),0,0
    assert row==check.positions(z,t,j,0,(slot,))
    return row[:3]


@cache
def direct(z,caps,entry):
    a,b,c = entry
    d,e,f = [Q(t,1000) for t in caps]
    losses = [lambda s,x=x:max(Q(),(s-x)/(1-x)) for x in (d,e,f)]
    v,r,s = (1/(p*(1-x)) for p,x in zip(P,(d,e,f)))
    A = 1-v,1-r,1-s
    H,B,C = (h(min(1-Q(1,p),i)) for h,p,i in
             zip(losses,P,(Q(a,1000),Q(b,7),Q(c,11))))
    delta = losses[1](Q(b+1+z,7))-B
    assert B+delta<=1-r
    spare = max(Q(),d-Q(a,1000))
    w = max(v/5,v-spare/(1-d))
    assert 0<=w<=v<=1-H
    widths = {}
    for key in bits:
        i,k,m = key
        y = 1-r-B
        off = A[0]-H
        if not all(A):
            q = Q(1)
            for bit,g,h in zip(key,A,(H,B,C)):
                if not bit and g:
                    q *= 1-h/g
        else:
            if k:
                xy = Q(1) if i else off/A[0]
            elif i:
                xy = y/A[1]
            else:
                # The part of total mass at most 1-H-w off the common
                # event contributes a signed width off-w to rank zero.
                xy = max(Q(),off*(y-delta)+(off-w)*delta)/(A[0]*A[1])
            q = xy if m else xy*(1-C/A[2])
        widths[key] = q
    pure = ((1-H-w)*(1-B)+w*(1-B-delta))*(1-C)
    if z and 2*r>1:
        w2 = max(v/5,v-max(Q(),spare-Q(4,25))/(1-d))
        inc = w*delta + (w2-w)*(losses[1](Q(b+1,7))-B)
    else:
        inc = w*delta
    credit = C*((1-H)*B+inc)
    assert check.prev.cell(z,caps,a,b,c,0,0)==(
        H,tuple(widths[k] for k in bits),pure,credit)
    return H,widths,pure,credit


def mean(seq):
    return sum(seq,Q())/len(seq)


@cache
def compare(z,l,u,caps,code):
    geometry(z,l,u)
    if z>=3:
        return 0
    ts = [i for i in range(16) if 2*i%2**l==2*u]
    values = [[direct(z,caps,counts(z,t,j,code[-1])) for t in ts] for j in range(9)]
    H,W,U,credit = check.envelope(z,l,u,caps,code)
    assert credit==sum(r[-1] for row in values for r in row)/864
    for a in range(l,5):
        ranks = [min(4,5-i.bit_length()) for i in range(len(ts))]
        # [0,2) has rank >=4, [2,4) rank 3, [4,8) rank 2, [8,16) rank 1.
        assert ranks == [4 if i<2 else 3 if i<4 else 2 if i<8 else 1 for i in range(len(ts))]
        def band(vals):
            return mean([t for i,t in enumerate(vals) if ranks[i]==a])
        mixed = sorted(band(sorted(t[0] for t in row)) for row in values)
        assert H[0][a-1]==min(mixed) and H[1][a-1]==mean(mixed[3:])
        for key in bits:
            high = sorted(band(sorted((t[1][key] for t in row),reverse=True)) for row in values)
            assert W[key,a,False]>=max(high) and W[key,a,True]>=mean(high[:6])
    if l==4:
        assert all(row[2]==row[3] for row in H)
    for a in range(1,6):
        physical = [max(mean([t[2] for i,t in zip(ts,row) if (2*i-x)%2**a==0])
                        for x in {2*i%2**a for i in ts}) for row in values]
        assert U[min(a,4),False]>=max(physical) and U[min(a,4),True]>=mean(physical)
    return 9*len(ts)


def run():
    check.install()
    nominal = split()
    records = Counter()
    full = locations = 0
    print("case residues32 tests depth4 grouped")
    for tag in check.profiles:
        code = check.code_for(tag)
        locations += addresses(code)
        cert = json.load(gzip.open(check.here/(tag+".gz")))
        keys = [k for k,v in cert if k[0]=="p"]
        records.update(k[0] for k,v in cert)
        grouped = 0
        for key in keys:
            _,z,l,u,d,e,f,order = key
            full += compare(z,l,u,(d,e,f),code)
            _,group = check.first.request(key,code,"333T")
            assert group == (z==1 and Q(2000,7*(1000-e))<=1)
            grouped += group
        print(tag,nominal[tag],len(keys),sum(k[2]==4 for k in keys),grouped,flush=True)
    print("projected residues",locations,"physical cells with multiplicity",full)
    print("records",sorted(records.items()))
    print("PASS")


if __name__=="__main__":
    run()
