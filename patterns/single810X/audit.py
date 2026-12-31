"""Reconstruct the physical counts, deletion gaps and exposed lifts of 810."""
from collections import Counter
from fractions import Fraction as Q
from math import gcd,lcm,ceil
from pathlib import Path
import sys
if not __debug__:raise RuntimeError('Assertions required')
if __package__:
    from . import check
else:
    import check
from supportDKX import audit as base
from batchDKX import audit as old
P=lcm(810,16,125)
core=check.core
assert P==162000 and core.mixed[810]==(1,4,1,0,0)


def rates(tag):
    # The normalized digits are 0,1,2,3,4 for 10,30,40,60,F.
    # Lift 4 for 100, lift 9 for 150 and lift 14 for 250.
    i112=int(tag[3])
    i336=int(tag[6])
    e=int(tag[-1])
    options=[None]
    if e in (1,3,5):
        sets=[]
        for a in range(2*e,400,16):
            if a%5 in (0,1,2,3) or a%25 in (4,9):
                for x in range(a,lcm(400,240,150),400):
                    if x%6:continue
                    assert (x%5 in (0,1,3) or (x%5==2 and (x%8==2 or x%16==6))
                            or x%25 in (4,9))
            else:sets.append(a%25)
        assert sorted(sets)==[14,19,24]
        options=sets
    examples=[]
    for a in range(4,810,6):
        if a%5!=4:continue
        for lift in options:
            cnt=Counter()
            for x in range(a,P,810):
                if (x%4==2 and x%25==4) or x%125==14:continue
                if x%16==2*e and x%25==lift:continue
                columns=1+(x%4==0)+(x%16==2*i112)+(x%16==2*i336)
                cnt[x//2%8,columns]+=1
            examples.append(cnt)
    assert len(examples)==27*len(options)
    record=Counter()
    for cnt in examples:record|=cnt
    assert record in examples and len(record)==8
    return record


def run():
    assert sys.argv[3:]==['--signed']
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    check.install()
    base.prior.check=check
    octets=base.octets
    octets.geometry=base.digits.previous.geometry
    octets.check=check.t
    octets.direct=base.prior.direct
    rows=(check.m.here/'masks.txt').read_text().splitlines()[1:15]
    raw={(row.split()[0],i) for row in rows for i in range(8)}
    assert len(raw)==112
    expected=[]
    for tag,cert in check.weights():
        key=tag[:7]
        limits=rates(tag)
        e=int(tag[-1])
        code=check.code_for(tag)
        targets=[e] if e<8 else range(0,8,2 if e==8 else 1)
        for i in targets:raw.remove((key,i))
        parent=check.m.code_for(key)
        for n in set(core.mixed)|set(core.domain(check.cut)[0][1]):
            for x in range(gcd(n,144)):
                accept=check.m.allowed(n,x,parent,None,check.cut)
                if n==400:accept=accept and x//2%8 in targets
                if n==540:accept=accept and x%12!=10
                if n in (1008,2592):accept=accept and x%2==1
                if n in (990,2310):accept=accept and x%6==4
                assert check.allowed(n,x,code,None,check.cut)==accept,(tag,n,x,accept)
                base.stats['addresses']+=1
        def counts(z,t,j,slot):
            a,b,c,omit=old.counts(z,t,j,key)
            if z and (2*t-2*e)%16==0 and e<8:a+=40
            assert (a,b,c,omit)==check.position(z,t,j,0,code[14:])
            return a,b,c,omit
        octets.counts=counts
        tests=[(k,v) for k,v in cert if k[0]=='p']
        jobs={}
        direct=Q()
        extra=Q()
        w=0
        for k,v in tests:
            _,z,l,u,d,e7,f,order=k
            base.stats['cells']+=octets.compare(z,l,u,(d,e7,f),code)
            req=check.request(k,code,check.cut)
            assert 810 not in req[1]
            if req not in jobs:jobs[req]={**check.price(req),810:0}
            if z==1:
                for (i,col),cnt in limits.items():
                    if (2*i-2*u)%2**l==0:
                        loss=Q(max(0,1000*col-7*e7),7*(1000-e7))
                        direct+=v*Q(1000*cnt,P*(1000-d))*(1-loss)
            extra+=v*check.t.envelope(z,l,u,(d,e7,f),code)[3]
            w+=v
        count,gap=core.check(code,check.cut,None,cert,bounds,jobs)
        assert count==len(tests)
        low=gap+extra*10**15//w
        expense=ceil(direct*10**15/w)
        assert low>expense
        expected.append((tag,count,low,expense))
    assert not raw
    print('cases',len(expected),'tests',sum(n for _,n,_,_ in expected))
    for k,n in sorted(base.stats.items()):print(k,n)
    for mode in ('fast','signed'):
        rows=(check.here/(mode+'.txt')).read_text().splitlines()[1:]
        assert len(rows)==len(expected)
        for text,(tag,n,low,expense) in zip(rows,expected):
            k,nt,a,b,v=text.split()
            assert k==tag and int(nt)==n
            assert int(b)==expense and int(a)-expense==int(v)>0
            if mode=='signed':assert int(a)-low in (0,1)
        print(mode,'minimum',min((int(t.split()[-1]),t.split()[0]) for t in rows))
    print('PASS')


if __name__=='__main__':run()
