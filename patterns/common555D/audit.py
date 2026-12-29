"""Enumerate the 555D branches and reconstruct the physical and compressed terms."""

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
from kernel import A, J
from row270.sieve import histogram

if not __debug__:
    raise RuntimeError("Enable assertions")


def split():
    positions = [(0,None),(3,None),(5,None)] + [(1,i) for i in range(3)]
    choices = [(3,None),(5,None)] + list(product(range(2), range(9)))
    counts = Counter()
    # Half of 28, quarter of 40, halves of 60 and 100, parity of 250,
    # regions and thirds of 126 and 198, region and ninth of 270.
    for a,b,c,d,e,(f,t),(g,v),(z,j) in product(
        range(2),range(4),range(2),range(2),range(2),positions,positions,choices
    ):
        shift, = [i for i in range(4) if (a+i)%2 == 0 and (b+i)%4 < 2]
        s,h,p = (b+shift)%4, (c+shift)%2, (d+shift)%2
        tag = f"{s}{h}{p}"
        branch = y = 0
        if tag == "111":
            if e:
                tag,branch = "111A",1
            elif f != 1:
                tag,branch = "111B",2
            elif g != 1:
                tag,branch = "111C",3
            else:
                branch = 4 if t==v else 5
                order = list(dict.fromkeys([t,v,0,1,2]))
                assert order.index(t)==0 and order.index(v)==branch-4
                if z == 1:
                    tag,y = "L",order.index(j%3)
                    # Exchange ninths within each third to send j to y.
                    normal = [order.index(i%3)+3*((i//3-j//3)%3) for i in range(9)]
                    assert sorted(normal)==list(range(9)) and normal[j]==y
                elif z == 0:
                    tag = "R"  # No other ternary constraint in this region.
                    assert sorted((i-j)%9 for i in range(9))==list(range(9))
                else:
                    tag = "S"
        counts[tag,branch,y] += 1
    assert sum(counts.values())==46080 and len(counts)==20
    assert {tag for tag,b,y in counts}==set(check.names)=={p.stem for p in check.here.glob("*.gz")}
    print("nominal",sum(counts.values()),"R",sum(n for (t,b,y),n in counts.items() if t=="R"))
    return counts


def projections(code,extra=None):
    s,h,p,branch,tag,y = code[7:13]
    binary = {10:(2,0),22:(2,0),28:(4,0),40:(8,2*s),60:(4,2*h),
              70:(2,0),88:(2,0),100:(4,2*p),256:(2,0)}
    regions = {30:{0},150:{0},42:{4},60:{4},66:{4},210:{4}}
    if branch:
        binary[250] = (2,int(branch==1))
    if branch >= 2:
        regions[126] = {4} if branch>=3 else set(range(6))-{4}
    if branch >= 3:
        regions[198] = {4} if branch>=4 else set(range(6))-{4}
    if tag in ("S","L","R"):
        regions[270] = {"S":{1,3,5}, "L":{4}, "R":{0}}[tag]
    binary.update(extra or {})
    count = 0
    labels = set(check.core.mixed) | set(check.core.domain("555D")[0][1])
    assert 256 in labels and not labels & {96,108,162,192,486}
    for m in labels:
        d,r = binary.get(m,(1,0))
        allowed = regions.get(m,range(6))
        g = gcd(144,m)
        expected = {x%g for x in range(r,144,d) if x%6 in allowed}
        assert expected=={i for i in range(g) if check.core.allowed(m,i,code,None,"555D")}
        count += g
    return count


@cache
def direct(z,q,j,caps,params):
    s,h,p,branch,tag,y = params
    coords = {10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2*s,0),42:(0,1),
              60:(2*h,1),66:(0,1),70:(0,0),100:(2*p,0),150:(0,0),210:(0,1)}
    if branch>=2:
        coords[250]=(0,0)
    if branch>=3:
        coords[126]=(0,1)
    if branch>=4:
        coords[198]=(0,1+3*(branch-4))
    if tag in ("L","R"):
        coords[270]=(0,int(tag=="L")+3*y)
    return from_classes(z,q,j,caps,params,coords)


def from_classes(z,q,j,caps,params,coords):
    active = {m for m,(x,t) in coords.items()
              if (2*q-x)%gcd(m,16)==0 and (z+3*j-t)%gcd(m,27)==0}
    targets = active & {70,210}
    assert targets==({70} if z==0 else {70,210})
    single = active-targets
    a,b,c = [sum((Q(1,gcd(m,t**3)) for m in single if m%t==0),Q()) for t in (5,7,11)]
    d,e,f = [Q(t,1000) for t in caps]
    v = Q(1,5)/(1-d)
    M = max(v,min(1,(1-a)/(1-d)))
    U = min(1,(1-b)/(1-e))
    V = min(1,(1-c)/(1-f))
    assert b+Q(len(targets),7)<=Q(6,7)
    inside = min(1,(1-b-Q(len(targets),7))/(1-e))
    # Fill the available digits outside G first. Only the known exclusions
    # from 10 and 30 are used in this step.
    free = 5-len(active & {10,30})
    masses = [min(v,max(Q(),M-k*v)) for k in range(free)]
    assert sum(masses)==M
    joint = M*U-sum(masses[:-1])*U-masses[-1]*inside
    assert check.n.physical(z,q,j,caps,params)==(1-M,1-U,1-V,joint,Q())
    return M,U,V,joint


def average(values):
    return sum(values,Q())/len(values)


def band(row,a):
    # After sorting from largest to smallest, average just one binary band.
    vals = sorted(row,reverse=True)
    N = 2**(4-a)
    return sum(vals[N//2:N],Q())/(N-N//2)


@cache
def verify(z,l,r,caps,code,lookup=direct):
    H,W,P = check.core.factors(z,l,r,caps,code)
    if z>=3:
        assert H==((0,)*4,)*2 and not W and not P
        return 0
    qs = range(r,8,2**(l-1))
    rows = [[lookup(z,q,j,caps,code[7:]) for q in qs] for j in range(9)]
    for a in range(1,5):
        h = sorted(-band([M-1 for M,U,V,J0 in row],a) for row in rows)
        assert h[0]==h[2] and (H[0][a-1],H[1][a-1])==(h[0],average(h[3:]))
        m = 2**(4-max(a,l))
        pure = [average(sorted(((M*U-J0)*V for M,U,V,J0 in row), reverse=True)[:m])
                for row in rows]
        assert P[a,False]==max(pure) and P[a,True]==average(pure)
    steps = [Q(1000,t*(1000-x)) for t,x in zip((5,7,11),caps)]
    for bits in product(range(2),repeat=3):
        def factor(M,U,V,J0):
            num = [1 if i else x-v for i,x,v in zip(bits,(M,U,V),steps)]
            den = [1 if i else 1-v for i,v in zip(bits,steps)]
            if 0 in den:
                assert not J0
                for i,x in enumerate(den):
                    if not x:
                        assert not num[i]
                        num[i]=den[i]=1
            prod = num[0]*num[1] - (J0 if not any(bits[:2]) else 0)
            return prod*num[2]/Q(den[0]*den[1]*den[2])
        weights = [[factor(*cell) for cell in row] for row in rows]
        for a in range(l,5):
            vals = sorted(band(row,a) for row in weights)
            assert W[bits,a,False]==max(vals) and W[bits,a,True]==average(vals[:6])
    return len(qs)*9


def eligible(key,code):
    _,z,l,r,d,e,f,order = key
    original,grouped = check.request(key,code,"555D")
    assert grouped == (z==1 and Q(2000,7*(1000-e))<=1)
    if grouped:
        for (a,k), (mass,_) in histogram(original[0],A,J).items():
            if mass:
                assert a>=1 and k>=1
                for m in (70,210):
                    i,j,*low = check.core.mixed[m]
                    assert i<=a and j<=k and low==[1,1,0]
    return grouped


def run():
    check.install()
    counts = split()
    records = Counter()
    cells = addresses = 0
    expected = []
    print("tag branch ninth nominal tests grouped")
    for tag in check.names:
        cert = json.load(gzip.open(check.here/(tag+".gz")))
        records.update(k[0] for k,v in cert)
        for t,b,y in sorted(counts):
            if tag!=t:
                continue
            bits = "111" if len(tag)==1 else tag[:3]
            code = (1,0,1,1,0,0,0,*map(int,bits),b,tag,y)
            addresses += projections(code)
            tests = groups = 0
            for key,weight in cert:
                if key[0]!="p":
                    continue
                tests += 1
                _,z,l,r,d,e,f,order = key
                cells += verify(z,l,r,(d,e,f),code)
                groups += eligible(key,code)
            print(tag,b,y,counts[t,b,y],tests,groups,flush=True)
            expected.append((tag,b,y,tests,groups))
    print("records",sorted(records.items()))
    print("projected residues",addresses,"physical cells",cells)
    print("tests",sum(x[3] for x in expected),"grouped",sum(x[4] for x in expected))
    for mode in ("fast","signed"):
        header,*body=(check.here/(mode+".txt")).read_text().splitlines()
        assert header=="case branch ninth tests grouped margin"
        rows=[s.split() for s in body]
        assert [(r[0],*map(int,r[1:-1])) for r in rows]==expected
        assert all((int(r[-1])>0)==(r[0]!="R") for r in rows)
        print(mode,"minimum excluded",min(int(r[-1]) for r in rows if r[0]!="R"))
    print("PASS")


if __name__=="__main__":
    run()
