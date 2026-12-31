"""Check twelve comparisons independently on the normalized CRT grid."""
from collections import Counter
from functools import cache
from pathlib import Path
import sys
from math import gcd
if not __debug__:raise RuntimeError("Enable assertions")
if __package__:
    from . import row396 as check
else:
    import row396 as check
from small280V import audit as parity
from batch420DV.audit import coefficients
from quarterDistinctV import audit as previous
from octQ0 import audit as octets
stats=Counter()


def addresses(tag,code):
    h,u=map(int,(tag[0],tag[3]))
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),70:(2,0),
            88:(8,2*h),100:(4,2),112:(16,2*u),240:(2,0),250:(2,0),
            280:(4,0),396:(4,3)}
    zones={n:{0} for n in (30,60,150)}
    zones.update({n:{4} for n in (42,66,126,210,330,378,462)})
    zones[198]={4}
    zones[396]={5}
    zones[270]={3,5}
    support={}
    for line in (check.source.here/"signed.txt").read_text().splitlines():
        if line.startswith("m "):continue
        row=line.split()
        if row[0].isdigit():
            n,d,*rest=map(int,row)
            support[n]=(d,set(rest))
    assert len(support)==14 and support[336]==(12,{0,4,5,10,11})
    for n in set(check.core.mixed)|set(check.core.domain(check.cut)[0][1]):
        g=gcd(144,n)
        k,j=binary.get(n,(1,0))
        d,S=support.get(n,(1,{0}))
        desired={x%g for x in range(j,144,k) if x%6 in zones.get(n,range(6))
                 and x%d in S and (n!=420 or x%12 in (0,4,10))}
        assert desired and desired=={x for x in range(g) if check.allowed(n,x,code,None,check.cut)}
        stats['addresses']+=g


@cache
def counts(z,t,j,tag):
    a,b,c,s,omit=parity.counts(z,t,j,tag[:4])
    assert not s
    y=int(tag[4])
    if z==1 and (3*j+1-(1+3*y))%9==0:c+=1
    assert b<=4 and c+z<=10
    args=(a-8,b,c,omit,0)
    assert args==check.position(z,t,j,0,check.code_for(tag)[14:])
    return args


@cache
def direct(z,caps,entry):
    a,b,c,omit,p=entry
    if not z and not p:
        result=parity.direct(z,caps,(a+8,b,c,0,omit))
    else:
        assert not omit
        H,T,P=coefficients(z,caps,a+8,b,c,p,z)
        result=H,dict(zip(octets.bits,T)),P,0
    x,W,y,h=result
    assert check.cell(z,caps,*entry)==(x,tuple(W[k] for k in octets.bits),y,h)
    return result


@cache
def rectangles():
    # Build the compressed rectangles at literal resolution, splitting
    # directly at 18 rows. No midpoint formula or second price order.
    from row270 import sieve
    A,J=sieve.A,sieve.J
    assert A>=8 and J>=5
    width,height=47*2**(A-8),41*3**(J-5)
    sizes={m:(min(width,2**(A-a)),
              min(height,3**(J-b)) if m!=396 else 18*3**(J-5),e)
           for m,(a,b,*e) in sieve.mixed.items()}
    xx,yy=(sorted({0}|{s[i] for s in sizes.values()}) for i in range(2))
    assert xx[-1]==width and yy[-1]==height
    return [((x-x0)*(y-y0),{m:e for m,(w,h,e) in sizes.items() if x<=w and y<=h})
            for x0,x in zip(xx,xx[1:]) for y0,y in zip(yy,yy[1:])]


@cache
def review(req):
    from row270 import sieve
    w,fixed,(z,d,job)=req
    shape,caps,order,bands=job
    assert not w and not fixed and z==5 and d==(1,)
    assert shape==((47,)*41,5) and bands==(sieve.ZERO,sieve.ZERO)
    direct=sieve.experiment(caps,5,0)(order,rectangles())
    result=check.price(req)
    assert direct.keys()==result.keys()
    for m in direct:
        diff=result[m]-direct[m]
        assert 0<=diff<=1
        stats["extra_units"]+=diff
    stats["prices"]+=len(result)
    stats["orders"]+=1


def run():
    assert sys.argv[2:]==["--signed"]
    check.core.tables(Path(sys.argv[1]))
    check.install()
    octets.geometry=previous.geometry
    octets.check=check.t
    octets.direct=direct
    pending={k+y for k in ("0XL0","1XL0","3XL0","0XL2") for y in "012"}
    expected=[]
    for tag,cert in check.weights():
        code=check.code_for(tag)
        addresses(tag,code)
        pending.remove(tag)
        keys=[key for key,w in cert if key[0]=="p"]
        expected.append((tag,len(keys)))
        octets.counts=lambda z,t,j,slot:counts(z,t,j,tag)
        for key in keys:
            _,z,l,u,d,e,f,order=key
            stats["cells"]+=octets.compare(z,l,u,(d,e,f),code)
            if z==5:review(check.request(key,code,check.cut))
            if not z and l>=3 and u%4==1:
                w,fixed,(region,depths,job)=check.request(key,code,check.cut)
                assert w==88 and fixed==(10,30,40,60,100,150,250)
                assert not depths and order[-1]==70
                stats["clipped"]+=1
    assert not pending
    print("cases",len(expected),"tests",sum(n for k,n in expected))
    for k,n in sorted(stats.items()):print(k,n)
    for mode in ("fast","signed"):
        rows=[line.split() for line in (check.here/("row396-"+mode+".txt")).read_text().splitlines()[1:]]
        assert expected==[(k,int(n)) for k,n,v in rows]
        margin=min(int(v) for k,n,v in rows)
        print(mode,margin)
        assert margin>0
    print("PASS")


if __name__=="__main__":run()
