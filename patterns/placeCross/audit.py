"""Reconstruct the projected addresses, physical profiles and strip integrals."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import gcd

if __package__:
    from . import check
else:
    import check
from even210.audit import diagram, partition
from joint378.audit import compare
from together.prefix import direct
from place13 import audit as previous

if not __debug__:
    raise RuntimeError("Enable assertions")


def project(c, tag):
    code = c.code_for(tag)
    bits, mask, _, label = tag.split("-")
    assert code[7:] == (*map(int,bits), int(label), tuple(map(int,mask)), (0,1,2,3))
    binary = {10:(2,0), 22:(2,0), 28:(4,0), 40:(8,2), 60:(4,2*int(tag[1])),
              70:(2,0), 88:(2,0), 100:(4,2)}
    zones = {30:{0}, 42:{4}, 60:{0}, 66:{4}, 126:{4}, 150:{0}, 210:{4}}
    tag = tag[7:]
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
def physical(tag,z,t,j,k):
    bits, mask, label = tag.split("-", 2)
    a, b, d, mark = previous.physical(bits + "-" + label, z,t,j,k)
    # Replace the two odd quarters by the two actual quarters.
    a += 40*(z == 0)*((str(t%4) in mask) - (t%2))
    return a, b, d, mark


from place111.audit import factors

def audit(c, expected):
    partition()
    c.install()
    assert c.cut == "555T" and c.tags == expected
    fees = diagram(c.cut)
    masks, tests, grouped = 0, 0, 0
    samples, totals = {}, {}
    weights = c.packed.certificates(c.here,c.tags)
    for tag in c.tags:
        masks += project(c, tag)
        code = c.code_for(tag)
        cert = weights[tag]
        keys = [(key,w) for key,w in cert if key[0]=="p"]
        credit, count = Q(), 0
        for key,w in keys:
            _,z,l,u,a,b,d,order = key
            req = c.base.request(key,code,c.cut)
            absent, depths, job = req
            active = {150,210} - set(absent)
            hits = [z==1 or (z==0 and str(t%4) in tag[4:6]) for t in range(u,16,2**(l-1))]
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
    choices = [(a,b) for a in range(4) for b in range(4) if a%2==0 and b%2==1]
    masks = set()
    for a,b in choices:
        perm = [(x^2 if x%2==0 and a==2 else x) for x in range(4)]
        assert perm[1]==1 and perm[0]%2==perm[2]%2==0
        assert perm[a]==0 and perm[b]==b
        masks.add(f"{perm[a]}{perm[b]}")
    assert masks=={"01","03"}
    tags = tuple(f"{bits}-{mask}-{name}-{i}" for mask in sorted(masks) for bits in ("101", "111")
                 for name,ids in (("omit",(250,270,378,330,198,396)),("ninth",(0,1)))
                 for i in ids)
    audit(check,tags)
