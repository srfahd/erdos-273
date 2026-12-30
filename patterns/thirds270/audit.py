"""Independent masks, projections, changing support lengths and physical ranks."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations,product
import gzip
import json

if __package__:
    from . import check,physical
else:
    import check,physical
from even210.audit import diagram,partition
from joint378.audit import supports,compare

if not __debug__:
    raise RuntimeError("Enable assertions")


def placement(tag):
    return ({88:(2,0),280:(2,0)},{270:{4},420:{0,4},396:set(range(6))})


def audit(c):
    partition()
    c.install()
    assert c.cut=="555T"
    covered=set()
    for tag in c.tags:
        ori,x,y,i=tag.split("-")
        covered.add((ori,x,y,i))
        swap=lambda mask:"".join(sorted(mask.translate(str.maketrans("02","20"))))
        covered.add((ori,swap(x),swap(y),i))
    masks=list(map("".join,combinations("0123",3)))
    assert covered=={(ori,x,y,i) for ori,x,y,i in product(("101","111"),masks,masks,"01")
                     if (x,y)!=("012","012")}
    assert len(covered)==60 and len(c.tags)==36
    print("relative positions",len(covered))
    # Fix the third of 126. For every choice of the ninth of 270 and the
    # ninth of 378, check the normal forms under permutations of thirds
    # and independent permutations within each third.
    def kind(i,k):
        return i%3==0,k%3==0,i%3==k%3,i==k
    assert {kind(i,k) for i,k in product(range(9),repeat=2)}=={
            kind(i,k) for i in (0,1) for k in (0,1,2,3+i)}
    point=physical.physical
    ks=tuple(range(9))

    expected={}
    records=Counter()
    masks=0
    fees=diagram(c.cut)
    for tag in c.tags:
        masks+=supports(c,tag,placement)
        cert=json.load(gzip.open(c.here/(tag+".gz")))
        records.update(k[0] for k,v in cert)
        code=c.code_for(tag)
        sets=tuple(tuple(map(int,x)) for x in tag.split("-")[1:3])
        assert code[-2:]==sets
        keys=[(key,w) for key,w in cert if key[0]=="p"]
        averages=0
        credit=Q()
        for key,w in keys:
            _,z,l,u,a,b,d,order=key
            assert all(m in order for m in (150,210,420))
            absent,depths,job=c.prev.request(key,code,c.cut)
            hits=[z<2 and t%4 in sets[z] for t in range(u,16,2**(l-1))]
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
    audit(check)
