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
            88:(8,6),100:(4,2),250:(2,0),280:(2,0)}
    zones={m:{0} for m in (30,60,150,270)}
    zones.update({m:{4} for m in (42,66,126,198,210,330)})
    twelve={420:{0,4,10}}
    zones[378]=zones[396]=zones[336]={4}
    zones[240]={0}
    binary[240]=(16,2*int(tag[0]))
    binary[112]=(16,2*int(tag[1]))
    binary[336]=(16,0)
    zones[462],binary[600]={4},(2,0)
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
          60:(0,0),66:(0,1),88:(6,0),100:(2,0),126:(0,1),150:(0,0),
          250:(0,0),270:(0,0)}
    dest[240]=2*int(tag[0]),0
    dest[112]=2*int(tag[1]),0
    dest[336]=0,1
    dest[378]=0,1+3*int(tag[2])
    dest[198]=0,1+3*int(tag[3])
    active={m for m,(x,y) in dest.items()
            if (2*t-x)%gcd(m,32)==0 and (3*j+z-y)%gcd(m,27)==0}
    s=40*int({40,150}<=active)
    if s:active.remove(150)
    if {240,270}<=active:
        s+=200
        active.remove(270)
    low=[gcd(m,385**3) for m in active]
    total=sum(1000//w for w in low if w%5==0)
    n=int(not active.intersection({240,270}))+int(z==1)
    result=total,min(4,low.count(7)),low.count(11),n,s
    assert result==check.position(z,t,j,0,code[14:])
    return result


@cache
def direct(z,caps,entry):
    a,b,c,n,s=entry
    d,e,f=caps
    if n:
        assert n==1+z and a<=800
        physical(base,z,caps,a,b,c,n,z)
        H,high,pure,mixed=base(z,caps,a,b,c,n)
    else:
        assert not z and a in (688,848)
        mass=(min(Q(1),Q(1000-a,1000-d)),min(Q(1),Q(1000*(7-b),7*(1000-e))),
              min(Q(1),Q(1000*(11-c),11*(1000-f))))
        atom=(Q(200,1000-d),Q(1000,7*(1000-e)),Q(1000,11*(1000-f)))
        H=1-max(mass[0],atom[0])
        from math import prod
        high=tuple(prod(1 if i or v==1 else max(0,(w-v)/(1-v))
                        for i,v,w in zip(bits,atom,mass)) for bits in octets.bits)
        pure=prod(mass)
    credit=mixed if z else Q(min(s,max(0,a+s-d)),1000-d)
    assert check.cell(z,caps,*entry)==(H,high,pure,credit)
    return H,dict(zip(octets.bits,high)),pure,credit


def base(z,caps,a,b,c,n):
    return joint(z,caps,a,b,c,n,z)


def orbits():
    tags=Counter()
    for e,a,b in product(range(1,8,2),range(0,8,2),range(0,8,2)):
        if a==b:continue
        def flip(t):
            if t%2:
                return t^(e&4) if t%4==e%4 else t
            h=t^b
            return h^4 if a^b==6 and h%4==2 else h
        assert flip(1)%4==1 and flip(3)%4==3
        assert flip(e) in (1,3) and flip(a) in (2,4) and flip(b)==0
        assert all(((i-j)%m==0)==((flip(i)-flip(j))%m==0)
                   for i,j,m in product(range(8),range(8),(2,4,8)))
        for r,k,y in product(range(3),range(9),range(3)):
            def move(t):
                reverse=(k-r)%3==2 or ((k-r)%3==0 and (y-r)%3==2)
                return ((-1 if reverse else 1)*(t-r)%3)+3*((t//3-k//3)%3)
            assert not move(r)%3 and move(k) in (0,1)
            assert all(((i-j)%m==0)==((move(i)-move(j))%m==0)
                       for i,j,m in product(range(9),range(9),(3,9)))
            j=move(k)
            assert len({v for v in range(9) if v==j or v%3==0})==3+j
            for u in range(9):
                assert {(v-u)%9 for v in range(9)}==set(range(9))
                tags[str(flip(e))+str(flip(a))+str(j)+str(move(y)%3)]+=1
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
            flag,(zone,depths,job)=check.request(key,code,check.cut)
            assert flag==2*int(z and tag[2]=="1")
            if flag:assert job[3][0]==job[3][1]
            assert z==zone
            indices=[t for t in range(8) if t%(2**(l-1))==u]
            missing=sum(not z and t==int(tag[0]) for t in indices)
            assert depths==(l if missing else 0)
            if depths==4:assert order[-1]==70
            elif depths:
                assert Q(len(indices)-missing,len(indices))==1-Q(2**(depths-1),8)
            support[z,flag]+=1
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
