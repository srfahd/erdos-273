"""Literal addresses and sorted physical bounds, including the omitted third."""
from collections import Counter
from functools import cache
from math import gcd
if not __debug__:raise RuntimeError('Assertions required')
if __package__:
    from . import check
else:
    import check
from markSmall60V import audit as basic
from octQ0 import audit as octets
m=check.m
stats=Counter()


def addresses(code):
    h=code[-4]
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),70:(2,0),
            88:(8,0),100:(4,2),112:(16,2*h),250:(2,1),240:(2,0),
            280:(4,0),420:(2,0),180:(4,0)}
    zones={n:0 for n in (30,60,150,180)}
    zones[270]=0 if code[-2]=="0F" else 4
    zones.update({n:4 for n in (42,66,126,198,210,330,336,378,462)})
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
                 if (n not in zones or x%6==zones[n]) and x%d in S
                 and (n!=336 or x%16!=2*h)}
        assert desired and desired=={x for x in range(g) if check.allowed(n,x,code,None,m.cut)}
        stats['addresses']+=g


@cache
def counts(z,t,j,tag,u):
    a,b,c,s,omit=basic.counts(z,t,j,tag)
    # The residue 12u vanishes modulo 4 and selects 3u modulo 9.
    x=next(v for v in range(2*t,864,32) if v%27==3*j+z)
    if (x-12*u)%gcd(864,180)==0:a+=200
    code=check.code_for(tag,u)
    expected=a,b,c,s,omit,False
    assert check.position(z,t,j,0,code[14:])==expected
    if u==1:
        # Simultaneously interchange the two thirds off ninth zero in R0.
        other=j if z else 3*(j//3)+(-j)%3
        assert check.position(z,t,other,0,(2,*code[15:]))==expected
        stats['transport']+=1
    return expected[:-1]


def run():
    check.install()
    octets.geometry=basic.previous.geometry
    octets.check=m.t
    octets.direct=basic.direct
    expected=[]
    for tag,u,cert in check.weights():
        code=check.code_for(tag,u)
        addresses(code)
        octets.counts=lambda z,t,j,slot:counts(z,t,j,tag,u)
        keys=[key for key,v in cert if key[0]=='p']
        expected.append((tag,u,len(keys)))
        for key in keys:
            _,z,l,h,d,e,f,order=key
            caps=d,e,f
            stats['cells']+=octets.compare(z,l,h,caps,code)
            if z>=2:continue
            if u==1:
                other=(*code[:14],2,*code[15:])
                assert m.t.envelope(z,l,h,caps,other)==m.t.envelope(z,l,h,caps,code)
            w,fixed,(zone,depths,job)=m.request(key,code,m.cut)
            assert zone==z
            if not z and l>=3 and h%4==1:
                assert w==80 and fixed==(10,30,40,60,100,150)+(270,)*(tag[1]=="F")
                assert not depths and order[-1]==70
                bands,H,pure=m.factors(z,l,h,caps,code)
                orig,weights0,bound,_=m.t.envelope(z,l,h,caps,code)
                assert (bands,pure)==(orig,bound)
                for (bits,k,r),value in H.items():
                    i,x,y=bits
                    g=weights0[(1,x,y),k,r]
                    assert value==(g if i else -w*g/(800-d))
                stats['clipped']+=1
            else:assert not w and not fixed
            ts=range(h,8,2**(l-1))
            size=sum(not counts(z,t,0,tag,u)[-1] for t in ts)
            if not depths:
                assert not z and not size and order[-1]==70
            else:
                assert sum(min(len(ts),2**(4-j)) for j in depths)==size*len(depths)
                if size<len(ts):assert size==4 and depths==(2,) and (l,h)==(1,0)
            if z:assert size==len(ts) and 7*(1000-e)>=2000
    print('cases',len(expected),'tests',sum(n for _,_,n in expected))
    for k,n in sorted(stats.items()):print(k,n)
    for mode in ('fast','signed'):
        data=(check.here/(mode+'.txt')).read_text().splitlines()[1:]
        rows=[line.split() for line in data]
        assert [(tag,int(u),int(n)) for tag,u,n,*_ in rows]==expected
        assert all(int(x)+int(y)==int(r)>0 for tag,u,n,x,y,r in rows)
        print(mode,min(int(row[-1]) for row in rows))
    print('PASS')
if __name__=='__main__':run()
