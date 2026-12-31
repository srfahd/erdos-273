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


def rates(tag):
    # All placements at 810 in the progression of 42. We use 0,1,2,3,4
    # at 10,30,40,60,F and 4 and 14 as lifts at 100 and 250.
    i112=int(tag[3])
    i336=int(tag[-1])
    examples={k:[] for k in 'DCF'}
    for a in range(4,810,6):
        d=a%5
        row=(a%27-1)//3
        kinds=set()
        if d==2:kinds.add("D")
        if d==3 or row==0:kinds.add("C")
        if d==4 and not row%3:kinds.add("F")
        if not kinds:continue
        counts=Counter()
        for x in range(a,P,810):
            if (not d or (d==2 and x%8==2) or (x%4==2 and x%25==4)
                    or x%125==14):continue
            columns=(1+(x%4==0)+(x%16==2*i112)+(x%16==2*i336)
                     +(x%9==1)+(x%27==1)+(d==3)*2)
            counts[x//2%8,min(columns,7)]+=1
        for k in kinds:examples[k].append(counts)
    bound={}
    for k in examples:
        expected=Counter()
        for i in range(8):
            cells=max(sum(n for (j,b),n in rec.items() if j==i) for rec in examples[k])
            if not cells:continue
            cols=min(b for rec in examples[k] for j,b in rec if j==i)
            expected[i,cols]=cells
        # The maximum counts and the smallest guaranteed numbers
        # of columns can be attained simultaneously in this relaxation.
        assert expected in examples[k]
        bound[k]=expected
    return bound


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
    raw={(key,i) for key in transport for i in (0,2,4,6)}
    expected=[]
    for tag,cert in check.weights():
        key=tag[:6]
        special=rates(tag)
        j336=int(tag[-1])
        code=check.code_for(tag)
        targets=[j336] if j336!=9 else range(0,8,2)
        for i in targets:raw.remove((key,i))
        parent=check.m.m.code_for(key)
        base.addresses(key,parent)
        for n in set(core.mixed)|set(core.domain(check.cut)[0][1]):
            for x in range(gcd(n,144)):
                accept=check.m.m.allowed(n,x,parent,None,check.cut)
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
        direct=Counter()
        extra=Q()
        w=0
        for k,v in tests:
            _,z,l,u,d,e,f,order=k
            base.stats["cells"]+=octets.compare(z,l,u,(d,e,f),code)
            req=check.request(k,code,check.cut)
            assert 810 not in req[1]
            if req not in jobs:jobs[req]={**check.price(req),810:0}
            if z==1:
                for kind,events in special.items():
                    for (i,col),cnt in events.items():
                        if (2*i-2*u)%2**l==0:
                            loss=Q(max(0,1000*col-7*e),7*(1000-e))
                            direct[kind]+=v*Q(1000*cnt,P*(1000-d))*(1-loss)
            extra+=v*check.t.envelope(z,l,u,(d,e,f),code)[3]
            w+=v
        count,gap=core.check(code,check.cut,None,cert,bounds,jobs)
        assert count==len(tests)
        low=gap+extra*10**15//w
        costs=[ceil(direct[k]*10**15/w) for k in 'DCF']
        assert low>max(costs)
        expected.append((tag,count,low,costs))
    assert not raw
    print("cases",len(expected),"tests",sum(n for _,n,_,_ in expected))
    for k,n in sorted(base.stats.items()):print(k,n)
    for mode in ("fast","signed"):
        rows=(check.here/(mode+".txt")).read_text().splitlines()[1:]
        assert len(rows)==len(expected)
        for text,(tag,n,low,costs) in zip(rows,expected):
            k,nt,a,*values=text.split()
            assert k==tag and int(nt)==n
            assert len(values)==3
            if mode=="signed":assert int(a)-low in (0,1)
            for x,y in zip(costs,values):
                assert int(y)>0 and int(y)-int(a)+x in (0,1)
        for j in range(3,6):
            print(mode,j,min((int(t.split()[j]),t.split()[0]) for t in rows))
    print("PASS")


if __name__=="__main__":run()
