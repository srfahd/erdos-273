"""Recompute the ternary and binary averages for two ordinary targets."""
from fractions import Fraction as Q
from functools import cache
from itertools import product

if __package__:
    from . import check
else:
    import check
from evenPair import audit as other
from quarters150.audit import direct

if not __debug__:
    raise RuntimeError("Enable assertions")


def mean(values):
    return sum(values,Q())/len(values)


def band(seq,a):
    n=2**(4-a)
    return mean(seq[n//2:n])


@cache
def compare(z,l,u,caps,tag):
    code=check.prev.code_for(tag)
    H,W,P,C=check.lost.envelope(z,l,u,caps,code)
    if z>=3:
        assert not W and not P and not C and not any(H[0]+H[1])
        return
    rows=[]
    for j in range(9):
        row=[]
        for q in range(u,8,2**(l-1)):
            data=other.direct(z,q,j,tag)
            assert data[1]<=3
            row.append(direct(caps,data+(z,)))
        rows.append(row)
    for a in range(l,5):
        seq=sorted(band(sorted(x[0] for x in row),a) for row in rows)
        assert H[0][a-1]==H[1][a-1]==min(seq)==max(seq)
        for bits in product(range(2),repeat=3):
            seq=sorted(band(sorted((x[1][bits] for x in row),reverse=True),a) for row in rows)
            assert W[bits,a,False]==max(seq)
            assert W[bits,a,True]==mean(seq[:6])
    for a in range(1,5):
        n=2**(4-max(a,l))
        seq=[mean(sorted((x[2] for x in row),reverse=True)[:n]) for row in rows]
        assert P[a,False]==max(seq) and P[a,True]==mean(seq)


def run():
    check.install()
    assert set(check.tags)=={f"{n:03b}4" for n in range(8) if n not in (5,7)}
    certs=check.certs()
    masks=0
    expected={}
    for tag in check.tags:
        masks+=other.supports(check.cut,tag)
        keys=[key for key,w in certs[tag] if key[0]=="p"]
        for _,z,l,u,d,e,f,order in keys:
            compare(z,l,u,(d,e,f),tag)
        expected[tag]=len(keys)
    print("projections",masks,"profiles",compare.cache_info().currsize)
    print("comparisons",len(expected),"tests",sum(expected.values()))
    for mode in ("fast","signed"):
        values={}
        path=check.here/(mode+".txt")
        for line in path.read_text().splitlines()[1:]:
            cut,tag,n,m=line.split()
            assert cut==check.cut and tag not in values
            assert expected[tag]==int(n) and int(m)>0
            values[tag]=int(m)
        assert values.keys()==expected.keys()
        print(mode,"minimum",*min((v,t) for t,v in values.items()))
    print("PASS")


if __name__=="__main__":
    run()
