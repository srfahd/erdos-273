"""Reconstruct the projected addresses, physical profiles and strip integrals."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import gcd, prod
import gzip
import json

if __package__:
    from . import check
else:
    import check
from even210.audit import diagram, partition
from joint378.audit import compare
from together.prefix import direct

if not __debug__:
    raise RuntimeError("Enable assertions")


def project(c, tag):
    code = c.code_for(tag)
    assert code[7:] == (1, 1, 1, int(tag.split("-")[1]), (0, 2), (0, 1, 2, 3))
    binary = {10:(2,0), 22:(2,0), 28:(4,0), 40:(8,2), 60:(4,2),
              70:(2,0), 88:(2,0), 100:(4,2)}
    zones = {30:{0}, 42:{4}, 60:{0}, 66:{4}, 126:{4}, 150:{0}, 210:{4}}
    if tag.startswith("omit-"):
        m = int(tag.split("-")[1])
        if m in (250, 270):
            binary[m] = (2,1)
        else:
            zones[m] = set(range(6)) - {4}
    if tag in ("omit-330","omit-378"):
        binary[250]=(2,0)
        zones[270]={0,4}
    if tag.startswith("ninth-") or tag in ("omit-198", "omit-396"):
        binary[250] = (2,0)
        zones[330] = {4}
        zones[270] = {4} if tag.startswith("ninth-") else {0,4}
    labels = set(c.core.mixed) | set(c.core.domain(c.cut)[0][1])
    assert (set(binary) | set(zones)) <= labels
    n = 0
    for m in labels:
        d, residue = binary.get(m, (1,0))
        choices = zones.get(m, range(6))
        g = gcd(m,144)
        expected = {i % g for i in range(residue,144,d) if i % 6 in choices}
        assert expected == {i for i in range(g) if c.allowed(m,i,code,None,c.cut)}
        n += g
    return n


@cache
def physical(tag, z, t, j, k):
    # Transform the binary and ternary coordinates separately. A value
    # (x,y) is tested modulo the corresponding part of each modulus.
    points = {10:(0,0), 22:(0,0), 28:(0,0), 30:(0,0), 40:(2,0),
              42:(0,1), 60:(2,0), 66:(0,1), 70:(0,0), 100:(2,0),
              126:(0,1), 210:(0,1)}
    if tag in ("omit-330","omit-378"):
        points[250]=(0,0)
    if t % 4 in (0,2):
        points[150] = (0,0)
    if tag.startswith("ninth-") or tag in ("omit-198", "omit-396"):
        points.update({250:(0,0), 330:(0,1)})
    if tag.startswith("ninth-"):
        points[270] = (0, 1 + 3*int(tag[-1]))
    live = [gcd(m,385**3) for m,(x,y) in points.items()
            if (2*t-x) % gcd(m,32) == (z+3*j-y) % gcd(m,27) == 0]
    assert live.count(35) == 1+z
    return (sum(1000//x for x in live if x in (5,25,125)),
            live.count(7), live.count(11), live.count(55))


@cache
def factors(c, z, caps, length, b, d, mark):
    # Integrate the nested intervals before taking the discount average.
    rates = tuple(Q(1000,1000-h) for h in caps)
    v, x, y = (r/p for p,r in zip((5,7,11), rates))
    U = min(1, max(v, rates[0]*(1-Q(length,1000))))
    B = [max(0, 1-x*(7-b-i)) for i in range(2+z)]
    C = [max(0, 1-y*(11-d-i)) for i in range(1+mark)]
    assert B[-1] <= 1-x and C[-1] <= 1-y
    paired = z == 1 and x <= Q(1,2)
    copies = (2,) if paired else (1,)*(1+z)
    budget = max(0, rates[0]*(1-Q(length,1000))-1)
    widths = []
    for _ in copies:
        reduction = min(budget, v*Q(4,5))
        widths.append(v-reduction)
        budget -= reduction
    delta = B[copies[0]]-B[0]
    leap = C[-1]-C[0]
    H, high, pure, credit = c.cell(z, caps, length, b, d, mark)
    assert H == 1-U
    ends = sorted({0, U, v, *widths})
    area = Q()
    for lo,hi in zip(ends,ends[1:]):
        hits = sum(n for n,w in zip(copies,widths) if hi <= w)
        area += (hi-lo)*(C[0]*B[hits] + B[0]*(C[mark*int(hi<=v)]-C[0]))
    assert area == credit

    def complementary(X,Y,Z,a,f):
        assert min(X,Y-len(widths)*a,Z-f) >= 0
        return ((Y-len(widths)*a)*(Z-f)*X
                + sum(a*(Z-f)*(X-w) for w in widths) + Y*f*(X-v))
    assert pure == complementary(U,1-B[0],1-C[0],delta,leap)
    for (i,j,k),result in zip(product(range(2),repeat=3),high,strict=True):
        if i or max(v,x,y) == 1:
            val = prod(1 if bit or a == 1 else 1-loss/(1-a)
                       for bit,a,loss in zip((i,j,k),(v,x,y),(1-U,B[0],C[0])))
        else:
            Y = 1 if j else 1-x-B[0]
            Z = 1 if k else 1-y-C[0]
            den = (1-v)*(1 if j else 1-x)*(1 if k else 1-y)
            raw = complementary(U-v,Y,Z,0 if j else delta,0 if k else leap)
            val = max(0,raw)/den
        assert val == result


def audit(c, expected):
    partition()
    c.install()
    assert c.cut == "555T" and c.tags == expected
    fees = diagram(c.cut)
    masks, tests, grouped = 0, 0, 0
    samples, totals = {}, {}
    for tag in c.tags:
        masks += project(c, tag)
        code = c.code_for(tag)
        cert = json.load(gzip.open(c.here/(tag+".gz")))
        keys = [(key,w) for key,w in cert if key[0]=="p"]
        credit, count = Q(), 0
        for key,w in keys:
            _,z,l,u,a,b,d,order = key
            req = c.base.request(key,code,c.cut)
            absent, depths, job = req
            active = {150,210} - set(absent)
            hits = [z==1 or (z==0 and t%2==0) for t in range(u,16,2**(l-1))]
            assert active == (({150} if z==0 else {210}) if any(hits) else set())
            assert job[2] == tuple(m for m in order if m not in absent)+absent
            if active:
                assert len(depths)==1 and min(len(hits),2**(5-depths[0])) == sum(hits)
            if z==1 and 2*Q(1000,7*(1000-b)) <= 1:
                count += 1
                samples.setdefault(l,req)
            if z<2:
                for t,j in product(range(u,16,2**(l-1)),range(9)):
                    row = physical(tag,z,t,j,9)
                    assert row == c.position(z,t,j,9,code[7:])
                    factors(c,z,(a,b,d),*row)
            credit += w*compare(c,physical,(9,),z,l,u,(a,b,d),tag)
        totals[tag] = (len(keys),count,credit*10**15//sum(w for key,w in keys))
        tests += len(keys)
        grouped += count
    print("fees",fees,"residues",masks,"rank profiles",compare.cache_info().currsize)
    print("physical profiles",factors.cache_info().currsize)
    print("comparisons",len(c.tags),"tests",tests,"grouped",grouped)
    diffs = Counter()
    for l in sorted(samples):
        diffs += direct(samples[l])
    assert diffs == {0:517*len(samples)}
    print("prefix sample depths",sorted(samples),"prices",diffs[0])
    for mode in ("fast","signed"):
        header,*rows = (c.here/(mode+".txt")).read_text().splitlines()
        assert header=="case tests grouped base credit margin"
        data = [x.split() for x in rows]
        assert [x[0] for x in data] == list(c.tags)
        for tag,n,t,b,v,r in data:
            assert totals[tag] == (int(n),int(t),int(v))
            assert int(b)+int(v)==int(r)>0
        print(mode,"minimum",*min((int(r[-1]),r[0]) for r in data))
    print("PASS")


if __name__=="__main__":
    audit(check,tuple("omit-"+str(m) for m in (250,270,378,330,198,396)))
