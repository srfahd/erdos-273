"""Reconstruct the projected addresses, physical profiles and strip integrals."""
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
from even210.audit import diagram, partition
from joint378.audit import compare
from together.prefix import direct

if not __debug__:
    raise RuntimeError("Enable assertions")


def project(c, tag):
    code = c.code_for(tag)
    assert code[7:] == (1, int(tag[1]), 1, int(tag.split("-")[2]), (1, 3), (0, 1, 2, 3))
    binary = {10:(2,0), 22:(2,0), 28:(4,0), 40:(8,2), 60:(4,2*int(tag[1])),
              70:(2,0), 88:(2,0), 100:(4,2)}
    zones = {30:{0}, 42:{4}, 60:{0}, 66:{4}, 126:{4}, 150:{0}, 210:{4}}
    tag = tag[4:]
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
              42:(0,1), 60:(2*int(tag[1]),0), 66:(0,1), 70:(0,0), 100:(2,0),
              126:(0,1), 210:(0,1)}
    tag = tag[4:]
    if tag in ("omit-330","omit-378"):
        points[250]=(0,0)
    if t % 4 in (1,3):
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


from place111.audit import factors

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
            hits = [z==1 or (z==0 and t%2==1) for t in range(u,16,2**(l-1))]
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


if __name__ == "__main__":
    for j in range(9):
        # 126 fixes third 0. Match the exceptional ninth of 270
        # while preserving this third as a set.
        k = int(j % 3 != 0)
        permutation = [(x % 3 if j % 3 != 2 else (-x) % 3)
                       + 3*((x//3 - j//3) % 3) for x in range(9)]
        assert sorted(permutation) == list(range(9)) and permutation[j] == k
        assert all((x % 3 == 0) == (permutation[x] % 3 == 0) for x in range(9))
    print("positions of 270",9,"representatives",2)
    tags = tuple(f"{bits}-{name}-{i}" for bits in ("101", "111")
                 for name,ids in (("omit",(250,270,378,330,198,396)),("ninth",(0,1)))
                 for i in ids)
    audit(check,tags)
