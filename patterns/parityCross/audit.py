"""Physical counts, complements, interval integration and independent rank sorting."""
from functools import cache, partial
from math import gcd

if __package__:
    from . import check
else:
    import check
from anchor02.audit import compare
from even210.audit import diagram,partition
from joint378.audit import compare as ranks
from fractions import Fraction as Q

if not __debug__:
    raise RuntimeError("Enable assertions")


def extra(tag):
    return (tag[:3],tag[7:]) in (("101","112"),("111","462"),("111","q1"))


@cache
def physical(tag,z,t,j,k):
    points={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),
            60:(2*int(tag[1]),0),66:(0,1),70:(0,0),100:(2,0),126:(0,1),
            210:(0,1)}
    key=tag[7:]
    if key.startswith("q"):points[280]=(2*int(key[-1]),0)
    if key=="r01":points[420]=(2,0)
    if extra(tag):points.update({250:(0,0),330:(0,1),378:(0,1+3*k)})
    if str(t%4) in tag[4:6]:points[150]=(0,0)
    live=[gcd(m,385**3) for m,(x,y) in points.items()
          if (2*t-x)%gcd(m,32)==0 and (z+3*j-y)%gcd(m,27)==0]
    assert live.count(55)==int(z==1 and extra(tag))
    a=sum(1000//x for x in live if x in (5,25,125))
    b,c,n=(live.count(x) for x in (7,11,35))
    assert b<=4 and c<=4 and 1+z<=n<=3+z
    return a,b,c,min(n,6-b),live.count(55)


def supports(c,tag,code):
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2*int(tag[1])),70:(2,0),
            88:(2,0),100:(4,2)}
    zones={30:{0},42:{4},60:{0},66:{4},126:{4},210:{4},150:{0}}
    key=tag[7:]
    if key.isdigit():
        binary[int(key)]=(2,1)
    else:
        binary.update({112:(2,0),280:(2,0)})
        for m in (240,336,420,462):zones[m]={0,4}
        if key=="r01":
            zones[420]={0}
            binary[420]=(4,2)
        else:
            binary[280]=(8,2*int(key[-1]))
    if extra(tag):
        binary[250]=(2,0)
        zones.update({330:{4},378:{4}})
    labels=set(c.core.mixed)|set(c.core.domain(c.cut)[0][1])
    assert (set(binary)|set(zones))<=labels
    total=0
    for m in labels:
        d,r=binary.get(m,(1,0))
        choices=zones.get(m,range(6))
        g=gcd(m,144)
        expected={i%g for i in range(r,144,d) if i%6 in choices}
        assert expected=={i for i in range(g) if c.allowed(tag,m,i,code,None,c.cut)}
        total+=g
    return total


def run(c,tags):
    cases=[partial(c.cell,mark=h) for h in range(2)]
    c.install()
    view=type("Profile",(),dict(code_for=c.code_for,cell=c.six.cell,b=c.prev.b))
    partition()
    assert c.cut=="555T" and set(c.tags)==set(tags)
    cert=check.base.certificates(c.here,tags)
    expected={}
    total=0
    for tag in c.tags:
        ks=tuple(range(9)) if extra(tag) else (9,)
        code=c.code_for(tag)
        assert code[7:10]==tuple(map(int,tag[:3])) and code[-2:]==(tuple(map(int,tag[4:6])),(0,1,2,3))
        total+=supports(c,tag,code)
        grouped=n=weight=0
        credit=Q()
        for key,w in cert[tag]:
            if key[0]!='p':continue
            _,z,l,u,d,e,f,order=key
            n+=1
            absent,depths,job=c.prev.request(key,code,c.cut)
            active={150,210}-set(absent)
            hits=[z==1 or (z==0 and str(t%4) in tag[4:6]) for t in range(u,16,2**(l-1))]
            assert active==({(150,210)[z]} if any(hits) else set())
            assert job[2]==tuple(m for m in order if m not in absent)+absent
            if any(hits):
                assert len(depths)==1
                assert min(len(hits),2**(5-depths[0]))==sum(hits)
            grouped+=z==1 and 7*(1000-e)>=2000
            caps=d,e,f
            weight+=w
            credit+=w*ranks(view,physical,ks,z,l,u,caps,tag)
            if z>=3:continue
            for k in ks if z else (9,):
                for t in range(u,16,2**(l-1)):
                    for j in range(9):
                        row=physical(tag,z,t,j,k)
                        actual=c.six.positions(z,t,j,k,code[7:])
                        assert row==actual
                        compare(cases[row[-1]],z,caps,*row)
        expected[tag]=n,grouped,credit*10**15//weight
    print("fees",diagram(check.cut),"residues",total)
    print("physical profiles",compare.cache_info().currsize,"rank profiles",ranks.cache_info().currsize)
    print("tests",sum(n for n,g,v in expected.values()),"grouped",sum(g for n,g,v in expected.values()))
    for mode in ("fast","signed"):
        h,*rows=(c.here/(mode+".txt")).read_text().splitlines()
        assert h=="case tests grouped base credit margin"
        assert [x.split()[0] for x in rows]==list(expected)
        for row in rows:
            tag,n,g,b,v,t=row.split()
            assert expected[tag]==(int(n),int(g),int(v))
            assert int(b)+int(v)==int(t)>0 and int(v)>=0
        print(mode,"minimum",min(int(x.split()[-1]) for x in rows))
    print("PASS")


if __name__=="__main__":
    tags=[]
    for b in ("101","111"):
        for i in (0,2):
            for j in (1,3):
                # If i=2 exchange 0 and 2, transporting the other addresses too.
                a=str(0 if i==2 else i)+str(j)
                for m in (112,240,280,336,420,462):tags.append(f"{b}-{a}-{m}")
    assert len(set(tags))==24
    run(check,set(tags))
