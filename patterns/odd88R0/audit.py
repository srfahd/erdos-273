"""Independent masks, projections, changing support lengths and physical ranks."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations,product

if __package__:
    from . import check,physical
else:
    import check,physical
from even210.audit import diagram,partition
from joint378.audit import supports,compare

if not __debug__:
    raise RuntimeError("Enable assertions")


def placement(tag):
    r,i,d,w,j=map(int,tag[-5:])
    binary={88:(8,2*r),112:(2,0),280:(2,0)}
    if d<2:binary[420]=(4,2*d)
    if w<2:binary[396]=(4,2*w)
    return binary,{240:{0,4},336:{4},420:{0},462:{4}}


def check_cases(tags):
    swap=lambda mask:"".join(sorted(mask.translate(str.maketrans("02","20"))))
    covered=set()
    for tag in tags:
        ori,x,y,key=tag.split("-")
        r,i,d,w,j=map(int,key)
        assert (r,i,d) in ((3,0,0),(1,3,0))
        split=ori=="111" and x=="023" and y in ("012","013") and r==3
        if split:
            assert i==0 and w in (0,1) and j in (0,1)
        else:
            assert w==j==8
        for a,b,c in product(range(3),range(2),range(3)):
            if i!=3 and i!=a:continue
            if w!=8 and w!=b:continue
            # The two thirds away from 126 are exchangeable when 198
            # is on the third of 126. The ninth of 378 is unrestricted.
            if j!=8 and j!=min(1,c):continue
            covered.add((ori,x,y,r,a,b,c))
            covered.add((ori,swap(x),swap(y),r,a,b,c))
    masks=list(map("".join,combinations("0123",3)))
    positions=product(("101","111"),masks,masks,(1,3),range(3),range(2),range(3))
    expected={t for t in positions if t[1:3]!=("012","012") and (t[3]==1 or t[4]==0)}
    assert covered==expected
    assert len(covered)==720 and len(tags)==len(set(tags))==42
    print("relative positions",len(covered))


def audit(c):
    partition()
    c.install()
    assert c.cut=="555T"
    weights=c.certificates()
    check_cases(weights)
    point=physical.physical
    ks=tuple(range(9))

    expected={}
    records=Counter()
    masks=0
    fees=diagram(c.cut)
    for tag in weights:
        masks+=supports(c,tag,placement)
        cert=weights[tag]
        records.update(k[0] for k,v in cert)
        code=c.code_for(tag)
        sets=tuple(tuple(map(int,x)) for x in tag.split("-")[1:3])
        assert code[7:]==tuple(map(int,tag[:3]+tag[-5:]))+sets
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
