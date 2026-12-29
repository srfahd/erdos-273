"""Independent rank coefficients for the grouped targets in region 1."""
from fractions import Fraction as Q
from functools import cache
from math import gcd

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
    kind=tag[-1]
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2*s),60:(4,2*h),70:(2,0),
            88:(2,0),100:(4,2*p),250:(2,0),280:(2,0)}
    zones={30:{0},42:{4},60:{0},66:{4},126:{0,1,2,3,5},150:{0},210:{4},420:{0,4}}
    zones[270]={0}
    if kind!="x":binary[88]=(8,2*int(kind))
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



from octQ0 import audit as octant
from types import SimpleNamespace
def ordinary(z,caps,a,b,c,p,r):
    H,W,P,C=check.base.single(z,caps,a,b,c,p,r)
    return H,W,P,C-Q(max(0,a-1000),1000-caps[0])


octant.check=SimpleNamespace(prev=SimpleNamespace(cell=ordinary))


@cache
def direct(z,t,j,tag):
    s,h,p=map(int,tag[:3])
    points={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2*s,0),42:(0,1),
            60:(2*h,0),66:(0,1),70:(0,0),100:(2*p,0),150:(0,0),210:(0,1)}
    points.update({250:(0,0),270:(0,0)})
    if tag[-1]!="x":points[88]=(2*int(tag[-1]),0)
    active={m for m,(x,y) in points.items()
            if (2*t-x)%gcd(m,32)==0 and (z+3*j-y)%gcd(m,27)==0}
    assert 70 in active and (210 in active)==(z==1)
    low=[gcd(m,385**3) for m in active-{70,210}]
    row=sum(1000//w for w in low if w%5==0),low.count(7),low.count(11)
    assert row==check.position(z,t,j,0,check.code_for(tag)[7:])
    return row


@cache
def widths(z,caps,entry):
    H,W,P,C=octant.direct(z,caps,entry)
    C+=Q(max(0,entry[0]-1000),1000-caps[0])
    value=H,tuple(W[i] for i in octant.bits),P,C
    assert value==check.lost.prev.prev.cell(z,caps,*entry)
    return value


def lists(physical,z,l,caps,d,H,W,P,C):
    # Rebuild the 81 rows literally. The extremal deletion is allowed
    # to vary separately for each upper or lower bound.
    rows=[[widths(z,caps,p) for p in row] for row in physical]
    def lift(v):
        return sorted(list(v)*9)
    def mean(v):
        return sum(v,Q())/len(v)
    for a in range(l,5):
        size=2**(5-a)
        band=slice(size//2,size) if a<4 else slice(0,1)
        seq=lift(mean(sorted(x[0] for x in row)[band]) for row in rows)
        assert H[0][a-1]==seq[0]
        assert H[1][a-1]==mean(seq[27:81-d])
        for i,bits in enumerate(octant.bits):
            seq=lift(mean(sorted((x[1][i] for x in row),reverse=True)[band]) for row in rows)
            assert W[bits,a,False]==seq[-1]
            assert W[bits,a,True]==mean(seq[d:54])
    for a in range(1,5):
        n=1 if a==4 else 2**(5-max(a,l))
        seq=lift(mean(sorted((x[2] for x in row),reverse=True)[:n]) for row in rows)
        assert P[a,False]==seq[-1] and P[a,True]==mean(seq[d:])
    seq=lift(sum(x[3] for x in row) for row in rows)
    assert C==sum(seq[:81-d])/7776



def run():
    partition()
    visits=set()
    for bits in check.base.tags:
        s=int(bits[0])
        for r in range(4):
            q=r if r%2==s else 1-s
            visits.add(bits+("x" if bits in check.free else str(q)))
    assert visits==set(check.tags)
    print("orientation and quarter pairs",32,"representatives",len(visits))
    check.install()
    expected={}
    profiles=set()
    count=fees=0
    for cut in (check.cut,):
        fees+=diagram(cut)
        certs={t:check.cert(t) for t in check.tags}
        assert set(certs)==set(check.tags)
        for tag in check.tags:
            code=check.code_for(tag)
            assert code[:7]==(*map(int,tag[:3]),1,0,0,0)
            count+=supports(cut,tag)
            tests=groups=0
            for key,weight in certs[tag]:
                if key[0]!="p":continue
                _,z,l,u,d,e,f,order=key
                tests+=1
                job,group=check.first.request(key,code,cut)
                assert group==(z==1 and 2*Q(1000,7*(1000-e))<=1)
                groups+=int(group)
                if z>=3:
                    assert not group and l==1
                    continue
                q=range(u,16,2**(l-1))
                caps=d,e,f
                profile=z,l,u,caps,tag,code[5+z]
                if profile not in profiles:
                    profiles.add(profile)
                    physical=[[direct(z,t,j,tag) for t in q] for j in range(9)]
                    lists(physical,z,l,caps,code[5+z],*check.base.base.envelope(z,l,u,caps,code))
            expected[cut,tag]=tests,groups
    print("fees",fees,"projections",count,"profiles",len(profiles))
    print("comparisons",len(expected),"tests",sum(n for n,v in expected.values()),
          "grouped",sum(v for n,v in expected.values()))
    for mode in ("fast","signed"):
        values={}
        path=check.here/(mode+".txt")
        for line in path.read_text().splitlines()[1:]:
            cut=check.cut
            tag,n,v,m=line.split()
            assert (cut,tag) not in values
            assert expected[cut,tag]==(int(n),int(v))
            assert int(m)>0
            values[cut,tag]=int(m)
        assert values.keys()==expected.keys()
        print(mode,*min((v,c,t) for (c,t),v in values.items()))
        assert min(values,key=values.get)==(check.cut,"1010")
    print("PASS")


if __name__=="__main__":
    run()
