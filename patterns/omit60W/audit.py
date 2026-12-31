"""Independent orbit, address, physical and compressed-coefficient checks."""
from collections import Counter
from functools import cache
from itertools import product
from math import gcd

if __package__:
    from . import check
else:
    import check
from quarterDistinctV import audit as previous
from octQ0 import audit as octets
from anchor02.audit import compare as physical
from left198T.check import cell as joint
Q=check.Q

if not __debug__:
    raise RuntimeError("Enable assertions")


def directions(code):
    tag=code[-3]
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,0),70:(2,0),
            88:(8,2*int(tag[0])),100:(4,2),250:(2,0),280:(2,0)}
    zones={m:{0} for m in (30,60,150,270)}
    zones.update({m:{4} for m in (42,66,126,198,210,330)})
    twelve={420:{0,4,10}}
    n=0
    for m in set(check.core.mixed) | set(check.core.domain(check.cut)[0][1]):
        g=gcd(m,144)
        actual={r for r in range(g) if check.allowed(m,r,code,None,check.cut)}
        k,i=binary.get(m,(1,0))
        expected={t%g for t in range(i,144,k)
                  if t%6 in zones.get(m,range(6)) and t%12 in twelve.get(m,range(12))}
        assert actual==expected
        n+=g
    return n


@cache
def counts(z,t,j,tag):
    code=check.code_for(tag)
    dest={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),
          60:(0,0),66:(0,1),88:(2*int(tag[0]),0),100:(2,0),126:(0,1),150:(0,0),
          250:(0,0),270:(0,0)}
    active={m for m,(x,y) in dest.items()
            if (2*t-x)%gcd(m,32)==0 and (3*j+z-y)%gcd(m,27)==0}
    if 40 in active:active.discard(150)
    s=0
    if {60,270}<=active:
        active.remove(270)
        s=200
    low=[gcd(m,385**3) for m in active]
    total=sum(1000//w for w in low if w%5==0)
    result=total,low.count(7),low.count(11),s
    assert result==check.position(z,t,j,0,code[14:])
    return result


@cache
def direct(z,caps,entry):
    a,b,c,s=entry
    physical(base,z,caps,min(a,800),b,c,1+z,z)
    H,high,pure,mixed=base(z,caps,min(a,800),b,c,1+z)
    credit=mixed if z else Q(min(s,max(0,a+s-caps[0])),1000-caps[0])
    if a>800:
        d,e,f=caps
        assert z==0
        pure=Q(1000-a,1000-d)*min(1,Q(1000*(6-b),7*(1000-e)))*min(1,Q(1000*(11-c),11*(1000-f)))
    assert check.cell(z,caps,*entry)==(H,high,pure,credit),(z,caps,entry,check.cell(z,caps,*entry),(H,high,pure,credit))
    return H,dict(zip(octets.bits,high)),pure,credit


def base(z,caps,a,b,c,n):
    return joint(z,caps,a,b,c,n,z)


def orbits():
    tags=Counter()
    for q,r,u in product(range(4),range(3),range(9)):
        def flip(t):
            return t^2 if q==2 and t%2==0 else t
        assert flip(1)==1 and flip(3)==3
        assert all(((i-j)%m==0)==((flip(i)-flip(j))%m==0)
                   for i,j,m in product(range(8),range(8),(2,4,8)))
        def move(z,j):
            return (j-(r if z else u))%9
        # The third of 126 in R1 and the ninth of 270 in R0 are independent.
        assert move(1,r)%3==0 and move(0,u)==0
        assert all(((i-j)%m==0)==((move(z,i)-move(z,j))%m==0)
                   for i,j,m,z in product(range(9),range(9),(3,9),(0,1)))
        tags[str(flip(q))]+=1
    assert set(tags)==set(check.tags)
    print("placements",sum(tags.values()),"tags",sorted(tags.items()))


def run():
    check.install()
    orbits()
    octets.geometry=previous.geometry
    octets.check=check.t
    octets.direct=direct
    full=locations=0
    records=Counter()
    support=Counter()
    expected=[]
    for tag,cert in check.weights().items():
        code=check.code_for(tag)
        locations+=directions(code)
        octets.counts=lambda z,t,j,old:counts(z,t,j,tag)
        keys=[k for k,v in cert if k[0]=="p"]
        records.update(k[0] for k,v in cert)
        for key in keys:
            _,z,l,u,d,e,f,order=key
            full+=octets.compare(z,l,u,(d,e,f),code)
            if z>=2:continue
            zone,depths,job=check.request(key,code,check.cut)
            assert z==zone
            cols=range(u,8,2**(l-1))
            keep=sum(int(z or i%4!=1) for i in cols)
            assert sum(min(len(cols),8>>(j-1)) for j in depths)==keep*len(depths)
            if not depths:assert keep==0 and order[-1]==150
            support[z]+=1
        rows=[(k,v) for k,v in cert if k[0]=="p"]
        val=sum(v*check.t.envelope(z,l,u,(d,e,f),code)[3]
                for (_,z,l,u,d,e,f,order),v in rows)
        expected.append((tag,len(keys),val*10**15//sum(v for k,v in rows)))
    for mode in ("fast","signed"):
        lines=(check.here/(mode+".txt")).read_text().splitlines()
        assert lines[0]=="case tests base credit margin"
        assert len(lines)==len(expected)+1
        for line,row in zip(lines[1:],expected):
            tag,n,b,v,t=line.split()
            assert (tag,int(n),int(v))==row and int(b)+int(v)==int(t)>0
        print(mode,min((int(line.split()[-1]),line.split()[0]) for line in lines[1:]))
    print("residues",locations,"cells",full,"physical",direct.cache_info().currsize)
    print("records",records,"support",support)
    print("PASS")


if __name__=="__main__":
    run()
