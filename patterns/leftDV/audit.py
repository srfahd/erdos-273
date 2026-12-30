"""Audit the support restrictions, the third of 180, and the 198 envelopes."""
from collections import Counter
from functools import cache
from itertools import product
from math import gcd
from types import SimpleNamespace
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from markSmall60V import audit as basic
from end3FS0 import audit as prior
from octQ0 import audit as octets
m=check.m
stats=Counter()


def directions(code):
    q,path=code[-2]
    h=code[-4]
    assert code[14]==(9,9,99,4) and code[17]==3
    assert code[-3]=='small' and path in 'BCDF' and q in '03'
    assert h==0 or (h==2 and q=='0')
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),70:(2,0),
            88:(8,2*int(q)),100:(4,2),112:(16,2*h),250:(2,1),
            240:(2,0),280:(2,0),420:(2,0)}
    zones={n:0 for n in (30,60,150)}
    zones[270]=4 if path in "BC" else 0
    zones.update({n:4 for n in (42,66,126,198,210,330,378,462)})
    out=code[15]
    zones[180]=5 if out=="S" else 4
    if out in ("H","K"):binary[180]=4,2*(out=="K")
    table={}
    for line in (m.here/'support.txt').read_text().splitlines()[3:-1]:
        n,d,*rest=map(int,line.split())
        assert n not in table and 24%d==0 and n%d==0
        table[n]=d,set(rest)
    assert len(table)==39 and table[336]==(12,{4}) and table[180]==(12,{0,4,5,10,11})
    for n in set(m.core.mixed)|set(m.core.domain(m.cut)[0][1]):
        g=gcd(n,144)
        k,i=binary.get(n,(1,0))
        d,R=table.get(n,(1,{0}))
        expected={t%g for t in range(i,144,k) if (n not in zones or t%6==zones[n])
                  and t%d in R and (n!=336 or t%16!=2*h)}
        actual={r for r in range(g) if check.allowed(n,r,code,None,m.cut)}
        assert expected==actual and actual,(n,code,actual,expected)
        stats['addresses']+=g


@cache
def counts(z,t,j,tag,code):
    out,u,y=code[15:18]
    a,b,c,s,omit=basic.counts(z,t,j,tag)
    # Represent this cell modulo 32 times 27, keeping the fourth
    # binary and second ternary digits used here.
    v=next(x for x in range(2*t,864,32) if x%27==3*j+z)
    if out in ("H","K"):
        r=next(x for x in range(36) if x%4==2*(out=="K") and x%9==1+3*u)
        a+=200*int((v-r)%gcd(864,180)==0)
    if z:
        assert y in (0,1,2)
        c+=int((v-10-12*y)%gcd(864,198)==0)
    expected=a,b,c,s,omit,False,0,int((v-4)%gcd(864,462)==0)
    assert expected==check.position(z,t,j,0,code[14:])
    return expected


@cache
def direct(z,caps,entry):
    assert entry[-2:]==(0,z)
    a,b,c,s,omit=entry[:5]
    assert z or omit or a<800
    H,widths,pure,credit=prior.direct(z,caps,entry)
    assert check.cell(z,caps,*entry)==(H,tuple(widths[k] for k in octets.bits),pure,credit)
    if z and credit:stats['positive mixed profiles']+=1
    return H,widths,pure,credit


def compare(key,tag,code):
    _,z,l,u,d,e,f,order=key
    caps=d,e,f
    if z!=1:
        octets.counts=lambda z,t,j,slot:counts(z,t,j,tag,code)
        stats['cells']+=octets.compare(z,l,u,caps,code)
        if not z and l>=3 and u%4==1:
            w,fixed,(region,depths,job)=m.request(key,code,m.cut)
            assert w==80 and fixed==(10,30,40,60,100,150)+(270,)*(tag[1] in 'DF')
            assert not depths and order[-1]==70
            assert all(counts(z,t,j,tag,code)[4] for t in range(u,16,2**(l-1)) for j in range(9))
            stats['clipped']+=1
        return
    original=[]
    for y in range(3):
        concrete=(*code[:17],y,*code[18:])
        octets.counts=lambda z,t,j,slot:counts(z,t,j,tag,concrete)
        stats['cells']+=octets.compare(z,l,u,caps,concrete)
        original.append(check.prev.original(z,l,u,caps,concrete))
    actual=check.envelope(z,l,u,caps,code)
    assert all(v[0]==actual[0] for v in original)
    for k in (1,2):
        assert actual[k]=={x:max(v[k][x] for v in original) for x in original[0][k]}
    assert min(v[3] for v in original)==actual[3]
    if code[16]==1:
        # Exchange thirds 1 and 2 in region 1, keeping 126 fixed.
        # The third of 198 is unrestricted and is transported as well.
        swapped=(*code[:16],2,*code[17:])
        assert check.envelope(z,l,u,caps,swapped)==actual
        assert m.request(key,swapped,m.cut)==m.request(key,code,m.cut)
        stats['swapped thirds']+=1


def run():
    assert sys.argv[3:] in (['--signed'],['--fast'])
    check.install()
    octets.geometry=basic.previous.geometry
    octets.check=SimpleNamespace(envelope=check.prev.original)
    octets.direct=direct
    pending=set()
    for q,p,i in product("03","BCDF","02"):
        if (q=="3" and i=="2") or (q+p=="3F"):continue
        tag=q+p+"S"+i
        pending.add((tag,"S",9))
        if p=="D":
            for h,j in product("HK",range(2)):pending.add((tag,h,j))
        else:pending.add((tag,"R",9))
    assert len(pending)==31
    for tag,out,third,cert in check.weights():
        pending.remove((tag,out,third))
        code=check.code_for(tag,out,third)
        assert code[15:17]==(out,third) and code[-2]==tag[:2] and code[-4]==int(tag[-1])
        directions(code)
        for key,w in cert:
            if key[0]=='p':
                compare(key,tag,code)
                stats["tests"]+=1
        stats["cases"]+=1
    assert not pending
    for k,n in sorted(stats.items()):print(k,n)
    print("PASS")


if __name__=="__main__":
    run()
