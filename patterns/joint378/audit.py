"""Independent projections, changing support lengths and physical rank calculations."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import gcd
import gzip
import json

if __package__:
    from . import check,physical
else:
    import check,physical
from even210.audit import diagram,partition

if not __debug__:
    raise RuntimeError("Enable assertions")


def placement(tag):
    return {88:(8,2*int(tag[-1])),280:(8,0),420:(4,0)}, {420:{4}}


def supports(c,tag,option):
    code=c.code_for(tag)
    s,h,p=map(int,tag[:3])
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2*s),60:(4,2*h),70:(2,0),
            100:(4,2*p),250:(2,0)}
    zones={30:{0},42:{4},60:{0},66:{4},210:{4},150:{0},
           126:{4},270:{0},198:{4},330:{4},378:{4},396:{4}}
    bin0,z0=option(tag)
    binary.update(bin0)
    zones.update(z0)
    labels=set(c.core.mixed)|set(c.core.domain(c.cut)[0][1])
    assert (set(binary)|set(zones))<=labels
    total=0
    for m in labels:
        d,r=binary.get(m,(1,0))
        choices=zones.get(m,range(6))
        g=gcd(m,144)
        expected={i%g for i in range(r,144,d) if i%6 in choices}
        assert expected=={i for i in range(g) if c.allowed(m,i,code,None,c.cut)},(tag,m)
        total+=g
    return total


def mean(s):
    return sum(s,Q())/len(s)


def rank(s,a):
    n=2**(5-a)
    return mean(s[n//2:n])


@cache
def compare(c,point,ks,z,l,u,caps,tag):
    code=c.code_for(tag)
    H,W,P,C=c.b.envelope(z,l,u,caps,code)
    if z>=3:
        assert not W and not P and not C and not any(H[0]+H[1])
        return Q()
    data=[]
    for k in ks if z else (9,):
        grid=[[c.cell(z,caps,*point(tag,z,t,j,k)) for t in range(u,16,2**(l-1))]
              for j in range(9)]
        data.append(grid)
    for a in range(l,5):
        h=sorted(rank(sorted(v[0] for v in row),a) for row in data[0])
        assert h[0]==h[2]==H[0][a-1] and mean(h[3:])==H[1][a-1]
        for i,bits in enumerate(product(range(2),repeat=3)):
            high=[sorted(rank(sorted((v[1][i] for v in row),reverse=True),a)
                         for row in grid) for grid in data]
            assert W[bits,a,False]==max(h[-1] for h in high)
            assert W[bits,a,True]==max(mean(h[:6]) for h in high)
    if l==4:
        assert all(r[2]==r[3] for r in H)
    for a in range(1,5):
        n=2**(5-max(a,l))
        pure=[[mean(sorted((v[2] for v in row),reverse=True)[:n]) for row in grid]
              for grid in data]
        assert P[a,False]==max(map(max,pure)) and P[a,True]==max(map(mean,pure))
    credit=min(sum(v[3] for row in grid for v in row) for grid in data)/(6*16*9)
    assert C==credit
    return credit


def audit(c,point,option,expected_tags,ks):
    partition()
    c.install()
    assert c.cut=="555T" and sorted(c.tags)==sorted(expected_tags)
    expected={}
    records=Counter()
    masks=0
    fees=diagram(c.cut)
    for tag in c.tags:
        masks+=supports(c,tag,option)
        cert=json.load(gzip.open(c.here/(tag+".gz")))
        records.update(k[0] for k,v in cert)
        code=c.code_for(tag)
        assert code[-2:]==((0,1,2),)*2
        keys=[(key,w) for key,w in cert if key[0]=="p"]
        averages=0
        credit=Q()
        for key,w in keys:
            _,z,l,u,a,b,d,order=key
            assert all(m in order for m in (150,210,420))
            absent,depths,job=c.prev.request(key,code,c.cut)
            hits=[z<2 and t%4!=3 for t in range(u,16,2**(l-1))]
            active={150,210}-set(absent)
            assert active==({(150,210)[z]} if any(hits) else set())
            assert job[2]==tuple(m for m in order if m not in absent)+absent
            if any(hits):
                assert set(depths)<={1,2,3}
                assert sum(min(len(hits),2**(5-h)) for h in depths)==sum(hits)*len(depths)
                if len(depths)>1:
                    assert depths==(1,2) and l==1 and sum(hits)==12
            averages+=len(depths)>1
            credit+=w*compare(c,point,ks,z,l,u,(a,b,d),tag)
        expected[tag]=len(keys),averages,credit*10**15//sum(w for key,w in keys)
    print("fees",fees,"residues",masks,"profiles",compare.cache_info().currsize)
    print("comparisons",len(expected),"records",sorted(records.items()))
    print("averages",sum(v[1] for v in expected.values()))
    for mode in ("fast","signed"):
        path=c.here/(mode+".txt")
        header,*rows=path.read_text().splitlines()
        assert header=="case tests base credit margin"
        data=[r.split() for r in rows]
        assert list(expected)==[r[0] for r in data]
        for tag,n,b,v,r in data:
            assert expected[tag][::2]==(int(n),int(v))
            assert int(b)+int(v)==int(r)>0
        print(mode,"minimum",*min((int(r[-1]),r[0]) for r in data))
    print("PASS")


if __name__=="__main__":
    tags=[f"{ori}-{q}" for ori in ("101","111") for q in range(4)]
    audit(check,physical.physical,placement,tags,(0,1))
