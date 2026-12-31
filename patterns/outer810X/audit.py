"""Verify the geometric and exception counts independently of the aggregate prices."""
from collections import Counter
from fractions import Fraction as Q
from math import gcd,lcm,ceil
from pathlib import Path
import sys
if not __debug__:raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from supportDKX import audit as base
P=lcm(810,16,125)
core=check.core
assert P==162000 and core.mixed[810]==(1,4,1,0,0)


def lifts():
    # Digits of 10,30,40,60,F numbered 0,1,2,3,4.
    # Lifts at 100,150,250 modulo 25 numbered 4,9,14.
    allowed={}
    for d in range(5):
        sets=[]
        for a in range(0,810,6):
            if a%5!=d:continue
            cnt=Counter()
            for x in range(a,P,810):
                if (d in (0,1) or (d==2 and (x%8==2 or x%16==6)) or
                    (d==3 and x%4==2) or (x%25==4 and x%4==2) or
                    x%25==9 or x%125==14):continue
                cnt[x//2%8]+=1
            sets.append(tuple(cnt[i] for i in range(8)))
        assert len(sets)==27 and len(set(sets))==1
        allowed[d]=sets[0]
    assert allowed[0]==allowed[1]==(0,)*8
    for d,row in allowed.items():print("digit",d,*row)
    return {"D":tuple(map(max,zip(allowed[2],allowed[3]))),"F":allowed[4]}


def run():
    assert sys.argv[3:]==["--signed"]
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    check.install()
    base.prior.check=check
    octets=base.octets
    octets.geometry=base.digits.previous.geometry
    octets.check=check.t
    octets.direct=base.prior.direct
    transport=base.transport()
    raw={(key,d,i) for key in transport for d in "DF" for i in (0,2,4,6)}
    expected=[]
    units=lifts()
    for tag,cert in check.weights():
        key=tag[:6]
        typ=tag[6]
        j336=int(tag[-1])
        code=check.code_for(tag)
        targets=[j336] if j336!=9 else range(0,8,2)
        for i in targets:raw.remove((key,typ,i))
        parent=check.m.code_for(key)
        base.addresses(key,parent)
        for n in set(core.mixed)|set(core.domain(check.cut)[0][1]):
            for x in range(gcd(n,144)):
                accept=check.m.allowed(n,x,parent,None,check.cut)
                if n==336:accept=accept and x//2%8 in targets
                assert check.allowed(n,x,code,None,check.cut)==accept
        def counts(z,t,j,slot):
            a,b,c,omit=base.counts(z,t,j,key)
            if z and j336!=9:
                x=next(x for x in range(2*t,864,32) if x%27==1+3*j)
                res=next(x for x in range(2*j336,48,16) if x%6==4)
                b=min(5,b+int((x-res)%gcd(336,864)==0))
            assert (a,b,c,omit)==check.position(z,t,j,0,code[14:])
            return a,b,c,omit
        octets.counts=counts
        tests=[(k,v) for k,v in cert if k[0]=="p"]
        jobs={}
        direct=Q()
        extra=Q()
        w=0
        for k,v in tests:
            _,z,l,u,d,e,f,order=k
            base.stats["cells"]+=octets.compare(z,l,u,(d,e,f),code)
            req=check.request(k,code,check.cut)
            assert 810 not in req[1]
            if req not in jobs:jobs[req]={**check.price(req),810:0}
            if z==0:
                number=sum(count for i,count in enumerate(units[typ]) if (2*i-2*u)%2**l==0)
                assert number==check.available(l,u,typ)
                direct+=v*Q(1000*number,P*(1000-d))
            extra+=v*check.t.envelope(z,l,u,(d,e,f),code)[3]
            w+=v
        count,gap=core.check(code,check.cut,None,cert,bounds,jobs)
        assert count==len(tests)
        low=gap+extra*10**15//w
        expense=ceil(direct*10**15/w)
        assert low>expense
        expected.append((tag,count,low,expense))
    assert not raw
    print("cases",len(expected),"tests",sum(n for _,n,_,_ in expected))
    for k,n in sorted(base.stats.items()):print(k,n)
    for mode in ("fast","signed"):
        rows=(check.here/(mode+".txt")).read_text().splitlines()[1:]
        assert len(rows)==len(expected)
        for text,(tag,n,low,expense) in zip(rows,expected):
            k,nt,a,b,v=text.split()
            assert k==tag and int(nt)==n
            assert int(b)==expense and int(a)-expense==int(v)>0
            if mode=="signed":assert int(a)-low in (0,1)
        print(mode,"minimum",min(int(t.split()[-1]) for t in rows))
    print("PASS")


if __name__=="__main__":run()
