"""Independent rank coefficients for the shortened traces of 150 and 210."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from math import gcd
import gzip
import json

if __package__:
    from . import check
else:
    import check
from even210.audit import diagram,partition

if not __debug__:
    raise RuntimeError("Enable assertions")


def supports(cut,tag):
    code=check.code_for(tag)
    s,h,p=map(int,tag[:3])
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2*s),60:(4,2*h),70:(2,0),
            88:(2,0),100:(4,2*p)}
    zones={30:{0},42:{4},60:{0},66:{4},210:{4},150:{0}}
    zones[126]={4}
    labels=set(check.core.mixed)|set(check.core.domain(cut)[0][1])
    assert (set(binary)|set(zones))<=labels
    total=0
    for m in labels:
        d,r=binary.get(m,(1,0))
        choices=zones.get(m,range(6))
        g=gcd(m,144)
        expected={i%g for i in range(r,144,d) if i%6 in choices}
        assert expected=={i for i in range(g) if check.allowed(m,i,code,None,cut)}
        total+=g
    return total


@cache
def physical(tag,z,q,j):
    s,h,p=map(int,tag[:3])
    _,x,y=tag.split("-")
    points={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2*s,0),42:(0,1),
            60:(2*h,0),66:(0,1),70:(0,0),100:(2*p,0),126:(0,1)}
    if str(q%4) in x:points[150]=(0,0)
    if str(q%4) in y:points[210]=(0,1)
    active={m for m,(x,y) in points.items()
            if (2*q-x)%gcd(m,16)==0 and (z+3*j-y)%gcd(m,27)==0}
    assert 70 in active
    low=[gcd(m,385**3) for m in active-{70,210}]
    row=sum(1000//w for w in low if w%5==0),low.count(7),low.count(11)
    a,b,(c,t)=check.position(z,q,j,0,check.code_for(tag)[7:])
    assert row==(a,b,c) and t==int(210 in active)
    return row+(t,)


from fiveQuarters.audit import direct


@cache
def compare(z,l,u,caps,tag):
    code=check.code_for(tag)
    H,W,P,C=check.b.envelope(z,l,u,caps,code)
    assert C==0
    if z>=3:
        assert not W and not P and not any(H[0]+H[1])
        return
    rows=[[direct(caps,physical(tag,z,q,j)) for q in range(u,8,2**(l-1))] for j in range(9)]
    def mean(v):
        return sum(v,Q())/len(v)
    def band(seq,a):
        n=2**(4-a)
        return mean(seq[n//2:n])
    for a in range(l,5):
        for row in rows:
            h=band(sorted(r[0] for r in row),a)
            assert H[0][a-1]==H[1][a-1]==h
        for bits in rows[0][0][1]:
            high=sorted(band(sorted((r[1][bits] for r in row),reverse=True),a) for row in rows)
            assert W[bits,a,False]==max(high) and W[bits,a,True]==mean(high[:6])
    if l==4:assert H[0][2]==H[0][3]
    for a in range(1,5):
        pure=[mean(sorted((x[2] for x in row),reverse=True)[:2**(4-max(a,l))]) for row in rows]
        assert P[a,False]==max(pure) and P[a,True]==mean(pure)


def run():
    partition()
    cut=check.cut
    check.install()
    from itertools import combinations
    covered=set()
    for tag in check.tags:
        ori,x,y=tag.split("-")
        covered.add((ori,x,y))
        flip=lambda a:"".join(sorted(a.translate(str.maketrans("02","20"))))
        covered.add((ori,flip(x),flip(y)))
    assert covered=={(ori,x,y) for ori in ("101","111")
                     for sub in map("".join,combinations("0123",2))
                     for x,y in (("0123",sub),(sub,"0123"))}
    assert len(covered)==24 and len(set(check.tags))==16
    print("relative positions",len(covered))
    orders,weights=json.load(gzip.open(check.here/"weights.gz"))
    assert set(weights)==set(check.tags)
    expected={}
    records=Counter()
    masks=0
    fees=diagram(cut)
    for tag in check.tags:
        masks+=supports(cut,tag)
        cert=weights[tag]
        for k,w in cert:
            if k[0]=="p":
                assert 0<=k[-1]<len(orders)
                k[-1]=orders[k[-1]]
        records.update(k[0] for k,v in cert)
        code=check.code_for(tag)
        keys=[key for key,w in cert if key[0]=="p"]
        averages=0
        for key in keys:
            _,z,l,u,a,b,c,order=key
            assert all(m in order for m in (150,210,420))
            absent,depths,job=check.request(key,code,cut)
            hits=[]
            for t in range(u,8,2**(l-1)):
                hits.append(z<2 and str(t%4) in tag.split("-")[z+1])
            active=set((150,210))-set(absent)
            assert active==({(150,210)[z]} if any(hits) else set())
            assert job[2]==tuple(m for m in order if m not in absent)+absent
            if any(hits):
                assert set(depths)<={1,2,3}
                # Length in eighths of the odd parity, before normalization.
                assert sum(min(len(hits),2**(4-h)) for h in depths)==sum(hits)*len(depths)
                if len(depths)>1:
                    assert depths==(1,2) and l==1 and sum(hits)==6
                    assert next(iter(active))%5==0
            averages+=len(depths)>1
            compare(z,l,u,(a,b,c),tag)
        expected[tag]=len(keys),averages
    print("fees",fees,"residues",masks,"profiles",compare.cache_info().currsize)
    print("comparisons",len(expected),"records",sorted(records.items()))
    print("averages",sum(v[1] for v in expected.values()))
    for mode in ("fast","signed"):
        path=check.here/(mode+".txt")
        header,*rows=path.read_text().splitlines()
        assert header=="case tests averages margin"
        data=[r.split() for r in rows]
        assert list(expected)==[r[0] for r in data]
        for tag,n,o,r in data:
            assert expected[tag]==(int(n),int(o))
            assert int(r)<0
        print(mode,"maximum",*max((int(r[-1]),r[0]) for r in data))
    print("PASS")


if __name__=="__main__":
    run()
