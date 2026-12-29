"""Independent orbit, support, physical-layer and transcript checks."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import gcd,prod
import gzip
import json

import check

if not __debug__:
    raise RuntimeError("Enable assertions")


def classify(a,b):
    # a is the residue of 352 modulo 32. b is the residue of 336 modulo 48.
    if a%2:
        return "S"
    slot = a//2
    target = slot%4 or (4 if slot%8 else 0)
    # The indicated XOR translations preserve the low-bit partitions.
    t = slot ^ target
    image = [x^t if x%4==slot%4 else x for x in range(16)]
    assert image[slot]==target
    if target!=4:
        tag = "A"+str(target)
    elif b%6!=4:
        tag = "Bx"
    else:
        q = (b//2)%8
        j = q%4 or q
        if q!=j:
            image = [x^4 if x%4==q%4 else x for x in image]
        assert image[q]%8==j and image[slot]==4
        tag = "B"+str(j)
    assert sorted(image)==list(range(16))
    for x,y in enumerate(image):
        assert y%4==x%4 and (y%8==0)==(x%8==0)
        assert image[x%8]%8==y%8
    return tag


def supports(code):
    t,q,at180 = code[-3:]
    assert at180=="free"
    binary = {10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),
              70:(2,0),88:(8,0),100:(4,2),112:(16,0),250:(2,0),
              396:(4,0),420:(4,2),352:(2,1) if t==16 else (32,2*t)}
    destinations = {m:{0} for m in (30,150,270)}
    destinations.update({m:{4} for m in (42,60,66,126,198,210,330,378,396,420)})
    if q<8:
        destinations[336] = {4}
        binary[336] = (16,2*q)
    if q==8:
        destinations[336] = set(range(6))-{4}
    count = 0
    labels = set(check.core.mixed)|set(check.core.domain("333T")[0][1])
    assert not labels.intersection({108,162,486,96,192,256})
    for m in labels:
        g = gcd(144,m)
        d,r = binary.get(m,(1,0))
        choices = destinations.get(m,range(6))
        expected = {i%g for i in range(r,288,d) if i%6 in choices}
        assert expected=={i for i in range(g) if check.allowed(m,i,code,None,"333T")}
        count += g
    return count


@cache
def lengths(z,t,j,k,params):
    slot,eighth,_ = params
    coords = {10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),
              60:(2,1),66:(0,1),70:(0,0),88:(0,0),100:(2,0),112:(0,0),
              126:(0,1),150:(0,0),198:(0,4),210:(0,1),250:(0,0),270:(0,0),
              330:(0,1),378:(0,1+3*k),396:(0,7),420:(2,1)}
    if slot<16:
        coords[352] = (2*slot,0)
    if eighth<8:
        coords[336] = (2*eighth,1)
    active = {m for m,(x,y) in coords.items()
              if (2*t-x)%gcd(m,32)==0 and (z+3*j-y)%gcd(m,27)==0}
    assert (active & {70,210,330})==({70,210,330} if z==1 else {70})
    single = active-{70,210,330,420}
    a,b,c = [sum((Q(1,gcd(m,p**3)) for m in single if m%p==0),Q()) for p in (5,7,11)]
    params0 = check.positions(z,t,j,k,params)
    assert params0==(1000*a,7*b,11*c,int(420 in active))
    return params0


@cache
def layers(z,caps,L,b,c,p):
    gamma = [Q(1000,1000-t) for t in caps]
    v,x,y = [a/t for a,t in zip(gamma,(5,7,11))]
    a = Q(L,1000)
    U = max(v,min(1,(1-a)*gamma[0]))
    B = [max(Q(),1-gamma[1]*(1-Q(b+i,7))) for i in range(4)]
    C,T = [max(Q(),1-gamma[2]*(1-Q(c+i,11))) for i in (0,z)]
    budget = max(Q(),(1-a)*gamma[0]-1)
    w = []
    for _ in range(3):
        length = max(v/5,v-budget)
        budget -= v-length
        w.append(length)
    g = 1+z
    widths = ([w[0]]*g+w[1:1+p]) if z and 2*x<=1 else w[:g+p]
    # Integrate the nested events one segment at a time.
    saving = C*U*B[0]+B[0]*v*(T-C)+max(Q(),a-1)*gamma[0]
    for i,(l,r) in enumerate(zip([0]+widths,widths)):
        saving += (r-l)*C*(B[len(widths)-i]-B[0])

    H,high,pure,credit = check.cell(z,caps,L,b,c,p)
    assert credit==saving and H==1-U
    for bits,got in [*zip(check.bits3,high),(None,pure)]:
        i,j,h = bits or (0,0,0)
        vx,vy,vz = (v,x,y) if bits else (0,0,0)
        X,Y,Z = (1 if i else U-vx),(1 if j else 1-B[0]-vy),(1 if h else 1-C-vz)
        denom = (1 if i else 1-vx)*(1 if j else 1-vy)*(1 if h else 1-vz)
        if not denom:
            continue
        d = min(1-x-B[0],B[g]-B[0]) if not j and not i else 0
        e = min(1-x-B[0]-d,B[1]-B[0]) if not j and not i and p else 0
        f = T-C if not h and not i else 0
        yy = [(Y-d-e,0),(d,w[0]),(e,w[1])]
        zz = [(Z-f,0),(f,v)]
        amount = sum(a1*a2*(X-max(s1,s2)) for a1,s1 in yy for a2,s2 in zz)
        assert max(0,amount)/denom==got
    return 1


def run():
    check.install()
    counts = Counter(classify(a,b) for a,b in product(range(32),range(48)))
    assert set(counts)==set(check.profiles)=={p.stem for p in check.here.glob("*.gz")}
    print("orbits",sum(counts.values()),sorted(counts.items()))
    projections = tests = groups = total = 0
    expected = []
    for tag in check.profiles:
        code = check.code_for(tag)
        projections += supports(code)
        cert = json.load(gzip.open(check.here/(tag+".gz")))
        keys = [k for k,v in cert if k[0]=="p"]
        grouped = 0
        for key in keys:
            _,z,l,u,d,e,f,order = key
            assert l<=3
            if z>=3:
                continue
            grouped += int(z==1 and 2*1000<=7*(1000-e))
            for t,j,k in product(range(u,16,2**(l-1)),range(9),range(3 if z else 1)):
                total += layers(z,(d,e,f),*lengths(z,t,j,k,code[-3:]))
        tests += len(keys)
        groups += grouped
        expected.append((tag,len(keys),grouped))
    print("residues",projections,"tests",tests,"grouped",groups,"entries",total)
    for mode in ("fast","signed"):
        path = check.here/(mode+".txt")
        rows = [s.split() for s in path.read_text().splitlines()[1:]]
        assert expected==[(t,int(n),int(g)) for t,n,g,a,b,c in rows]
        assert all(int(a)+int(b)==int(c)>0 for t,n,g,a,b,c in rows)
        print(mode,"minimum",*min((int(r[-1]),r[0]) for r in rows))
    print("PASS")


if __name__=="__main__":
    run()
