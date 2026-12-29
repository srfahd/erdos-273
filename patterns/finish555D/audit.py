"""Audit the seven refinements of R, retaining only region information at 198."""

from collections import Counter
from functools import cache
from itertools import product
import gzip
import json

if __package__:
    from . import check
else:
    import check
from common555D.audit import eligible, from_classes, projections, verify

if not __debug__:
    raise RuntimeError("Enable assertions")


def split():
    counts = Counter()
    # Thirds of 126,198 in R1, ninth of 270 in R0, binary residues of 112 and 88.
    for a,b,j,x,k in product(range(3),range(3),range(9),range(16),range(4)):
        assert (b-a)%3 in (0,1,2) and (a-a)%3==0
        assert sorted((t-j)%9 for t in range(9))==list(range(9))
        if x%2:
            tag = "S"
        else:
            q = x//2
            # Within the half of 28 both quarters are interchangeable.
            # In the opposite half only the two eighths in one quarter move.
            perm = [i if i%2!=q%2 else i ^ (q if not q%2 else q&4) for i in range(8)]
            assert sorted(perm)==list(range(8))
            for i,h in enumerate(perm):
                assert i%2==h%2 and (i%4==1)==(h%4==1)
                assert h%4==perm[i%4]%4
            if q%2:
                tag = "H"+str(perm[q])
                assert perm[q] in (1,3)
            else:
                assert perm[q]==0
                tag = "Q"+str(perm[k]%4)
        counts[tag] += 1
    assert sum(counts.values())==5184
    assert set(counts)==set(check.names)=={p.stem for p in check.here.glob("*.gz")}
    print("nominal",sum(counts.values()))
    return counts


@cache
def direct(z,q,j,caps,params):
    tag = params[-1]
    # No physical length at 198. No length at 88 unless its quarter is fixed.
    coords = {10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),60:(2,1),
              66:(0,1),70:(0,0),100:(2,0),126:(0,1),150:(0,0),210:(0,1),
              250:(0,0),270:(0,0)}
    if tag.startswith("H"):
        coords[112] = (2*int(tag[1]),0)
    if tag.startswith("Q"):
        coords[112] = (0,0)
        coords[88] = (2*int(tag[1]),0)
    return from_classes(z,q,j,caps,params,coords)


def run():
    check.install()
    counts = split()
    records = Counter()
    cells = addresses = 0
    expected = []
    print("tag nominal tests grouped")
    for tag in check.names:
        cert = json.load(gzip.open(check.here/(tag+".gz")))
        records.update(k[0] for k,v in cert)
        code = (1,0,1,1,0,0,0,1,1,1,4,"R",0,tag)
        extra = {112:(2,1)}
        if tag.startswith("H"):
            extra[112] = (16,2*int(tag[1]))
        if tag.startswith("Q"):
            extra = {112:(16,0),88:(8,2*int(tag[1]))}
        addresses += projections(code,extra)
        tests = groups = 0
        for key,weight in cert:
            if key[0]!="p":
                continue
            tests += 1
            _,z,l,r,d,e,f,order = key
            cells += verify(z,l,r,(d,e,f),code,direct)
            groups += eligible(key,code)
        print(tag,counts[tag],tests,groups,flush=True)
        expected.append((tag,tests,groups))
    print("records",sorted(records.items()))
    print("projected residues",addresses,"physical cells",cells)
    print("tests",sum(x[1] for x in expected),"grouped",sum(x[2] for x in expected))
    for mode in ("fast","signed"):
        header,*body=(check.here/(mode+".txt")).read_text().splitlines()
        assert header=="case tests grouped margin"
        rows=[s.split() for s in body]
        assert [(r[0],*map(int,r[1:-1])) for r in rows]==expected
        minimum=min(int(r[-1]) for r in rows)
        assert minimum>0
        print(mode,"minimum",minimum)
    print("PASS")


if __name__=="__main__":
    run()
