"""Recompute both kinds of tests and the small destination of 420."""
from fractions import Fraction as Q
from math import gcd

if __package__:
    from . import check
else:
    import check
from both250.audit import compare
from evenPair.audit import direct,lists

if not __debug__:
    raise RuntimeError("Enable assertions")


def supports(tag,code):
    cut=check.cut
    s,h,p,q=map(int,tag)
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2*s),60:(4,2*h),70:(2,0),
            88:(2,0),100:(4,2*p),250:(2,1),420:(2,1)}
    zones={30:{0},42:{4},60:{0},66:{4},126:{4},150:{0},210:{4}}
    if q!=4:binary[88]=(8,2*q)
    labels=set(check.core.mixed)|set(check.core.domain(cut)[0][1])
    assert (set(binary)|set(zones)|{280})<=labels
    total=0
    for m in labels:
        d,r=binary.get(m,(1,0))
        choices=zones.get(m,range(6))
        g=gcd(m,144)
        expected={i%g for i in range(r,144,d) if i%6 in choices}
        assert expected=={i for i in range(g) if check.core.allowed(m,i,code,None,cut)}
        total+=g
    return total


def run():
    certs=check.certs()
    assert set(check.tags)=={f"{n:03b}"+q for n in range(8)
                             for q in ("013" if n in (5,7) else "4")}
    expected={}
    profiles=set()
    count=0
    for tag in check.tags:
        check.install(tag)
        code=check.pair.code_for(tag)
        count+=supports(tag,code)
        tests=groups=0
        for key,w in certs[tag]:
            if key[0]!="p":continue
            _,z,l,u,d,e,f,order=key
            tests+=1
            caps=d,e,f
            if tag[-1]=="4":
                assert check.active and check.core.request is check.pair.first.prev.request
                compare(z,l,u,caps,tag)
                continue
            assert not check.active and check.core.request is check.pair.first.request
            job,group=check.core.request(key,code,check.cut)
            assert group==(z==1 and 2*Q(1000,7*(1000-e))<=1)
            groups+=int(group)
            if z>=3:continue
            profile=z,l,u,caps,tag
            if profile not in profiles:
                profiles.add(profile)
                addresses=range(u,16,2**(l-1))
                rows=[[direct(z,t,j,tag) for t in addresses] for j in range(9)]
                lists(rows,z,l,caps,0,*check.pair.lost.envelope(z,l,u,caps,code))
        expected[tag]=tests,groups
    print("projections",count,"profiles",compare.cache_info().currsize,len(profiles))
    print("comparisons",len(expected),"tests",sum(n for n,v in expected.values()),
          "grouped",sum(v for n,v in expected.values()))
    for mode in ("fast","signed"):
        values={}
        path=check.here/(mode+".txt")
        for line in path.read_text().splitlines()[1:]:
            cut,tag,n,v,m=line.split()
            assert cut==check.cut and tag not in values
            assert expected[tag]==(int(n),int(v)) and int(m)>0
            values[tag]=int(m)
        assert values.keys()==expected.keys()
        for single,t in ((True,"1004"),(False,"1011")):
            value,tag=min((v,k) for k,v in values.items() if k.endswith("4")==single)
            assert tag==t
            print(mode,"minimum",value,tag)
    print("PASS")


if __name__=="__main__":
    run()
