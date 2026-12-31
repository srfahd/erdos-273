"""Check ninths of 540, eighths of 336, physical coefficients and both clips."""
from fractions import Fraction as Q
from functools import cache
from math import gcd
if not __debug__:raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from digitX import audit as digits
from supportDKX import audit as base
from thirdX import audit as prior
from octQ0 import audit as octets
stats=digits.stats


def addresses(tag,code):
    h,u=map(int,(tag[0],tag[3]))
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),70:(2,0),
            88:(8,2*h),100:(4,2),112:(16,2*u),240:(2,0),250:(2,0),
            280:(4,0)}
    zones={n:{0} for n in (30,60,150)}
    zones.update({n:{4} for n in (42,66,126,210,330,378,462)})
    zones[198]={4}
    zones[270]={5}
    zones[336]={4}
    binary[336]=(16,2*int(tag[6]))
    zones[540]={4}
    binary[540]=(4,2)
    zones[396]={4}
    binary[396]=(4,2*int(tag[4]))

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
        if n==180:
            desired={x for x in desired if x%12==0}
        if n==240:
            desired={v for v in desired if v%48==6}
        if n==352:
            desired={v for v in desired if v%8==2*h}
            if tag[:5]=="3XL01":desired={v for v in desired if v%16==2*int(tag[5])}
        assert desired and desired=={x for x in range(g) if check.allowed(n,x,code,None,check.cut)},(tag,n,desired)
        stats['addresses']+=g


@cache
def counts(z,t,j,tag):
    a,b,c,omit=base.counts(z,t,j,tag[:6])
    i,jj=map(int,tag[6:])
    x=next(v for v in range(2*t,864,32) if v%27==3*j+z)
    s=next(v for v in range(2,108,4) if v%27==3*jj+1)
    if (x-s)%gcd(864,540)==0:a+=200
    w=next(v for v in range(2*i,48,16) if v%3==1)
    if (x-w)%gcd(864,336)==0:b=min(5,b+1)
    result=a,b,c,omit
    if z:assert a+8<=648
    assert result==check.position(z,t,j,0,check.code_for(tag)[14:])
    return result


def splits():
    pending=set()
    for k in base.transport():
        q,i,s=map(int,(k[0],k[3],k[5]))
        for y in range(0,8,2):
            if y==i:continue
            f=[t^4 if t%4==y%4 and y%4!=i and y>=4 else t for t in range(16)]
            assert sorted(f)==list(range(16))
            assert f[i]==i and all(f[t]==t for t in range(1,16,2))
            assert all(f[t]%4==t%4 for t in range(16))
            if s!=9:assert f[s]==s
            for t in range(16):
                assert all(f[t%d]%d==f[t]%d for d in (1,2,4,8))
            for a in range(q,16,4):
                if s!=9 and a!=s:continue
                for jj in range(1,9):
                    j=jj%3 or 3
                    tag=k+str(f[y])+str(j)
                    code=check.code_for(tag)
                    assert check.allowed(352,2*f[a]%16,code,None,check.cut)
                    pending.add(tag)
                    stats["raw eighths and ninths"]+=1
    assert len(pending)==42
    return pending


def run():
    check.install()
    prior.check=check
    octets.geometry=digits.previous.geometry
    octets.check=check.t
    octets.direct=prior.direct
    pending=splits()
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
            caps=d,e,f
            stats["cells"]+=octets.compare(z,l,u,caps,code)
            if z:continue
            w,fixed,(region,depths,job)=check.request(key,code,check.cut)
            assert region==0
            assert bool(depths)==(u%2==0)
            if l>=3 and u%4==1:single=40
            elif l==4 and u==3:single=240
            else:
                assert not w
                continue
            assert w==88 and fixed==(10,30,single,60,100,150,250)
            assert not depths and order[-1]==70
            for t in range(u,16,2**(l-1)):
                for j in range(9):
                    a,_,_,omit=counts(z,t,j,tag)
                    assert a+8==888 and omit
            bands,high,pure=check.factors(z,l,u,caps,code)
            B,H,P,_=check.t.envelope(z,l,u,caps,code)
            assert bands==B and pure==P and set(high)==set(H)
            for ((x,y,r),k,o),value in high.items():
                target=H[(1,y,r),k,o]
                assert value==target*(1 if x else -Q(88,800-d))
            stats["prefix "+str(single)]+=1
    assert not pending
    print("cases",len(expected),"tests",sum(n for k,n in expected))
    for k,n in sorted(stats.items()):print(k,n)
    for mode in ("fast","signed"):
        rows=[line.split() for line in (check.here/(mode+".txt")).read_text().splitlines()]
        assert expected==[(k,int(n)) for k,n,b,c,v in rows[1:]]
        assert all(int(b)+int(c)==int(v)>0 for k,n,b,c,v in rows[1:])
        print(mode,min((int(t[4]),t[0]) for t in rows[1:]))
    print("PASS")


if __name__=="__main__":run()
