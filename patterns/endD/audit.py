"""Reconstruct the physical cells, the mixed saving and the three envelopes."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import gcd
from types import SimpleNamespace
import sys
if not __debug__:raise RuntimeError('Enable assertions')
if __package__:
    from . import check
else:
    import check
from markSmall60V import audit as basic
from end3FS0.audit import direct as earlier
from octQ0 import audit as octets
m=check.m
stats=Counter()


def addresses(code):
    q,i,r,h=code[14]
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),70:(2,0),
            88:(8,2*int(code[-2][0])),100:(4,2),112:(16,2*code[-4]),250:(2,1),240:(2,0),
            280:(8,2*q),336:(16,2*i),420:(4,r%4),180:(4,0)}
    zones={n:0 for n in (30,60,150,180,270)}
    zones.update({n:4 for n in (42,66,126,198,210,330,336,378,462)})
    zones[420]=r%6
    support={}
    lines=(m.here/'support.txt').read_text().splitlines()
    for line in lines[3:-1]:
        n,d,*rest=map(int,line.split())
        assert 24%d==0 and n%d==0 and n not in support
        support[n]=d,set(rest)
    assert len(support)==39 and lines[-1]=='PASS'
    ns=set(m.core.mixed)|set(m.core.domain(m.cut)[0][1])
    for n in ns:
        g=gcd(n,144)
        v,j=binary.get(n,(1,0))
        d,S=support.get(n,(1,{0}))
        desired={x%g for x in range(j,144,v)
                 if (n not in zones or x%6==zones[n]) and x%d in S}
        assert desired and desired=={x for x in range(g) if check.allowed(n,x,code,None,m.cut)}
        stats['addresses']+=g


@cache
def counts(z,t,j,code):
    q,i,r,h=code[14]
    u,y=code[16:18]
    a,b,c,s,omit=basic.counts(z,t,j,code[-2]+'S'+str(code[-4]))
    v=next(x for x in range(2*t,864,32) if x%27==3*j+z)
    hit=lambda n,u:(v-u)%gcd(864,n)==0
    lift=lambda x,d,a,k:next(n for n in range(x,d*k,d) if n%k==a)
    a+=200*hit(180,lift(0,4,3*u,9))
    b+=hit(336,lift(2*i,16,1,3))
    if z:c+=hit(198,lift(0,2,1+3*y,9))
    p=int(hit(280,2*q))+hit(420,r)
    expected=(a,b,c,s,omit,False,p,int(hit(462,h)))
    assert check.positions(z,t,j,0,code[14:])==expected
    return expected


@cache
def direct(z,caps,entry):
    if entry[0]!=840 or entry[4]:
        return earlier(z,caps,entry)
    a,b,c,s,omit,large,p,r=entry
    assert a==840 and not any((z,s,omit,large,r))
    assert b+1+p<=5 and c in (1,2)
    d,e,f=caps
    def remaining(n,k,cap):
        return 1-Q(max(0,1000*k-cap*n),n*(1000-cap))
    v,x,y=(Q(1000,n*(1000-u)) for n,u in zip((5,7,11),caps))
    assert 0<max(v,x,y)<1
    V,W=remaining(7,b,e),remaining(11,c,f)
    mass=remaining(5,Q(21,5),d)
    assert mass==v*4/5
    pure=mass*remaining(7,b+1+p,e)*W
    widths={(i,j,k):Q(i)*(1 if j else (V-x)/(1-x))*(1 if k else (W-y)/(1-y))
            for i,j,k in octets.bits}
    assert check.cell(z,caps,*entry)==(1-v,tuple(widths[k] for k in octets.bits),pure,0)
    stats['saturated profiles']+=1
    return 1-v,widths,pure,Q()


def compare(key,code):
    _,z,l,u,d,e,f,order=key
    caps=d,e,f
    if z!=1:
        octets.counts=lambda z,t,j,slot:counts(z,t,j,code)
        stats['cells']+=octets.compare(z,l,u,caps,code)
        if not z and l>=3 and u%4==1:
            w,fixed,(region,depths,job)=m.request(key,code,m.cut)
            assert w==80 and fixed==(10,30,40,60,100,150,270)
            assert not depths and order[-1]==70
            assert all(counts(z,t,j,code)[4] for t in range(u,16,2**(l-1)) for j in range(9))
            stats['clipped']+=1
        return
    original=[]
    for y in range(3):
        concrete=(*code[:17],y,*code[18:])
        octets.counts=lambda z,t,j,slot:counts(z,t,j,concrete)
        stats['cells']+=octets.compare(z,l,u,caps,concrete)
        original.append(check.original(z,l,u,caps,concrete))
    actual=check.envelope(z,l,u,caps,code)
    for k in original:
        assert k[0]==actual[0] and k[3]>=actual[3]
        assert all(k[r][x]<=actual[r][x] for r in (1,2) for x in k[r])
    assert min(k[3] for k in original)==actual[3]


def run():
    assert sys.argv[3:] in (['--signed'],['--fast'])
    check.install()
    octets.geometry=basic.previous.geometry
    octets.check=SimpleNamespace(envelope=check.original)
    octets.direct=direct
    pending={(t,u,q,i,r) for t,u,q,i,r in product(("0DS0","0DS2","3DS0"),
            (0,1),(0,2),range(0,8,2),(0,4,10)) if i!=int(t[-1])}
    assert len(pending)==108
    expected=[]
    for args,cert in check.weights():
        pending.remove(args)
        code=check.code_for(*args)
        tag,u,q,i,r=args
        assert code[14:]==((q,i,r,4),"A",u,3,int(tag[-1]),"small",tag[:2],"111")
        keys=[key for key,w in cert if key[0]=='p']
        addresses(code)
        for key in keys:compare(key,code)
        expected.append((*args,len(keys)))
    assert not pending
    print('cases',len(expected),'tests',sum(r[-1] for r in expected))
    for k,n in sorted(stats.items()):print(k,n)
    for mode in ('fast','signed'):
        data=(check.here/(mode+'.txt')).read_text().splitlines()[1:]
        rows=[(line.split()[0],*map(int,line.split()[1:])) for line in data]
        assert [r[:6] for r in rows]==expected
        assert all(sum(r[6:9])==r[9]>0 for r in rows)
        print(mode,min(r[-1] for r in rows))
    print('PASS')
if __name__=='__main__':run()
