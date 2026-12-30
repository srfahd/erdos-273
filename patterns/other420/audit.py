"""Independent rank coefficients for the shortened traces of 150 and 210."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from math import gcd
from itertools import product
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
    zones.update({m:{4} for m in (126,198,330,378,396)})
    zones[270]=zones[420]={0}
    zones[336]=zones[462]={4}
    zones[240]={0,4}
    binary[250]=binary[280]=(2,0)
    half,p,w=map(int,tag[-3:])
    binary[420]=(4,2*half)
    if not half:binary[88]=(4,0)
    if w<9:binary[396]=(4,2*w)
    binary[112]=(2,0)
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
def physical(tag,z,q,j,k):
    s,h,p=map(int,tag[:3])
    _,x,y,_=tag.split("-")
    points={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2*s,0),42:(0,1),
            60:(2*h,0),66:(0,1),70:(0,0),100:(2*p,0),126:(0,1),250:(0,0),330:(0,1),270:(0,0)}
    half,p,w=map(int,tag[-3:])
    if p<9:points[198]=(0,1+3*p)
    points[378]=(0,1+3*k)
    points[420]=(2*half,0)
    if str(q%4) in x:points[150]=(0,0)
    if str(q%4) in y:points[210]=(0,1)
    active={m for m,(x,y) in points.items()
            if (2*q-x)%gcd(m,16)==0 and (z+3*j-y)%gcd(m,27)==0}
    assert 70 in active
    assert (330 in active)==bool(z)
    low=[gcd(m,385**3) for m in active]
    row=(sum(1000//w for w in low if w in (5,25,125)),low.count(7),low.count(11),low.count(35))
    assert row==check.position(z,q,j,k,check.code_for(tag)[7:])
    return row


from joint378.audit import compare
from joint378.physical import compare as complementary


def examine(z,l,u,caps,tag):
    compare(check,physical,(0,1,2),z,l,u,caps,tag)
    if z<2:
        for q,j,k in product(range(u,8,2**(l-1)),range(9),(0,1,2) if z else (9,)):
            complementary(z,caps,*physical(tag,z,q,j,k))


def run():
    partition()
    cut=check.cut
    check.install()
    from itertools import combinations
    covered=set()
    flip=lambda a:"".join(map(str,sorted((int(t)^2 if int(t)%2==0 else int(t)) for t in a)))
    triples=["".join(x) for x in combinations("0123",3)]
    def raw():
        for ori,x,y in product(("101","111"),triples,triples):
            if x==y=="012":continue
            for half,slot,p,w in product(range(2),range(4),range(3),range(2)):
                if not half and slot%2:continue
                yield ori,x,y,half,slot,min(1,p),w
    for tag in check.tags:
        ori,x,y,suffix=tag.split("-")
        half,p,w=map(int,suffix)
        assert p in (0,1,9) and w in (0,1,9)
        for t,a,b in product(range(4),range(2),range(2)):
            if not half and t%2:continue
            if p!=9 and a!=p or w!=9 and b!=w:continue
            covered.add((ori,x,y,half,t,a,b))
            covered.add((ori,flip(x),flip(y),half,t if t%2 else t^2,a,b))
    assert covered==set(raw())
    print("relative positions",len(covered))
    expected={}
    records=Counter()
    masks=0
    fees=diagram(cut)
    for tag,cert in check.certificates():
        masks+=supports(cut,tag)
        records.update(k[0] for k,v in cert)
        code=check.code_for(tag)
        keys=[key for key,w in cert if key[0]=="p"]
        averages=0
        for key in keys:
            _,z,l,u,a,b,c,order=key
            assert all(m in order for m in (150,210,420))
            absent,depths,job=check.prev.request(key,code,cut)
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
            examine(z,l,u,(a,b,c),tag)
        expected[tag]=len(keys),averages
    print("fees",fees,"residues",masks,"profiles",compare.cache_info().currsize)
    print("layers",complementary.cache_info().currsize)
    print("comparisons",len(expected),"records",sorted(records.items()))
    print("averages",sum(v[1] for v in expected.values()))
    for mode in ("fast","signed"):
        path=check.here/(mode+".txt")
        header,*rows=path.read_text().splitlines()
        assert header=="case tests averages base credit margin"
        data=[r.split() for r in rows]
        assert list(expected)==[r[0] for r in data]
        for tag,n,o,x,y,r in data:
            assert expected[tag]==(int(n),int(o))
            assert int(x)+int(y)==int(r)>0
        print(mode,"minimum",*min((int(r[-1]),r[0]) for r in data))
    print("PASS")


if __name__=="__main__":
    run()
