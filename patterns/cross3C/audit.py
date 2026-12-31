"""Reconstruct the physical cells, binary orbits, marks and elementary rates."""
from collections import Counter
from functools import cache
from fractions import Fraction as Q
from itertools import product
from math import gcd
if not __debug__:raise RuntimeError('Assertions required')
if __package__:
    from . import check
else:
    import check
from thirdX import audit as right
from octQ0 import audit as octets
from small280V import audit as counts280
from even112DV import audit as previous
from quarterDistinctV import audit as quarter
stats=Counter()


def orbit(p,i,r,f,e):
    # Exchange independent sibling eighths in quarters 1,2,3 and
    # exchange sixteenths inside the eighth of 352.
    for a,b,c,d in product(range(2),repeat=4):
        masks=(0,4*a,4*b,4*c)
        def perm(t):return t^masks[t%4]
        yield p,perm(i),perm(r)^(8*d),perm(f),perm(e)


def placements(cases):
    groups={(tag[:8],tag[-1]) for tag in cases}
    for prefix,w in groups:
        assert prefix=='3CL02021'
        digits=tuple(product('DSF','DSF'))
        def matches(mark,t):
            x,y=t
            if mark=='T':return x=='S'
            if mark=='G':return x=='F'
            if mark in 'SF':return y==mark
            if mark=='E':return x==y=='D'
            if mark=='P':return y=='F'
            if mark=='K':return y=='D'
            assert mark=='U'
            return True
        slots=tuple(product((0,2),range(0,8,2),range(3,16,4),range(8),range(8)))
        seen=set()
        for tag in cases:
            if tag[:8]!=prefix or tag[-1]!=w:continue
            check.code_for(tag)
            assert all(t=='9' or int(t) in domain for t,domain in zip(tag[8:13],
                       ((0,2),range(0,8,2),(3,7),range(8),range(8))))
            active=[t for t in digits if matches(tag[-2],t)]
            assert active
            for values in slots:
                if all(t=='9' or v==int(t) for v,t in zip(values,tag[8:13])):
                    seen.update(product(orbit(*values),active))
        target={(slot,t) for slot,t in product(slots,digits)
                if not (slot[-1]%2 and t[1]=='S')
                and not (slot[-1]%4==1 and t[1]=='D')}
        if w=='1':
            residual={(slot,t) for slot,t in target if slot[1]==4 and slot[3]%4==1
                      and slot[4]%4==3 and slot[4]!=slot[2]%8 and t==('D','D')}
            assert target-seen==residual and len(residual)==16
            stats['pending']+=len(residual)
            target-=residual
        assert target<=seen,(prefix,w,len(target-seen),next(iter(target-seen),None))
        stats['placements']+=len(target)


@cache
def physical(z,t,j,tag,selected=(0,3,6)):
    a,b,c,s,omit=counts280.counts(z,t,j,tag[:4])
    x=next(v for v in range(2*t,864,32) if v%27==3*j+z)
    p,i,r,f,e=map(int,tag[8:13])
    case,w=tag[-2:]
    c+=int(x%32==2*r and r!=9)
    if z:
        a+=40*int(x%16==2*f and a<=608)
        b=min(5,b+int(x%27==1)+int(x%16==2*i))
        c+=int(x%9==7)*(1+int(x%4==2*int(tag[7])))
    else:
        active=x%16==2*e
        charged=j in selected and x%4==0
        a+=200*charged
        if active and case!='U':a+=200
        drop=0
        if case=='P' and active:drop=80
        if case=='F' and active:drop=40
        if case=='E' and active and charged:drop=200
        if case=='G' and charged:drop=40
        a-=drop
        s+=drop
        omit=omit or case=='S' and active or case=='T' and charged
    extra=int(x%8==2*p)+int(x%12==(0,4,10)[int(w)])
    return a,b,c,s,omit,extra


@cache
def counts(z,t,j,tag):
    a,b,c,s,omit,extra=physical(z,t,j,tag)
    assert check.position(z,t,j,0,check.code_for(tag)[14:])==(a-8,b,c,s,omit,True,extra)
    return a,b,c,s,omit,extra


@cache
def direct(z,caps,entry):
    a,b,c,s,omit,extra=entry
    if not z and not b:
        assert omit and not extra
        row=previous.direct(z,caps,(a,b,c,s,omit,False))
        H,values,P,credit=row
        T=tuple(values[k] for k in octets.bits)
    elif z:
        assert not omit and not s
        H,T,P=right.coefficients(1,caps,a,b,c,extra,True)
        from fourOddDV.audit import saving
        credit=saving(caps,a,b,c)
    else:
        d,e,f=caps
        v,r,w=(Q(1000,q*(1000-cap)) for q,cap in zip((5,7,11),caps))
        V=max(v,min(Q(1),Q(1000-a,1000-d)))
        Y=min(Q(1),r*(7-b))
        Z=min(Q(1),w*(11-c))
        delta=Y-min(Q(1),r*(6-b))
        n=int(not omit)+extra
        widths=[min(v,max(v/5,Q(200+a+160*j-d,1000-d))) for j in range(n)]
        assert b+n<=6 and Y-n*delta>=r
        def value(i,j,k,pure=False):
            X=V if pure else V-v
            y=Y if pure else Y-r
            z=Z if pure else Z-w
            if i:X=1
            if j:y=1
            if k:z=1
            total=X*y
            if not i and not j:
                total=(X-v)*y
                wall=v
                for length in reversed(widths):
                    total+=(wall-length)*y
                    wall=length
                    y-=delta
                total+=wall*y
            den=1 if pure else (1 if i else 1-v)*(1 if j else 1-r)*(1 if k else 1-w)
            return max(Q(),total)*z/den
        H=1-V
        T=tuple(value(*k) for k in octets.bits)
        P=value(0,0,0,True)
        credit=Q(max(0,a+s-d)-max(0,a-d),1000-d)
    assert check.cell(z,caps,a-8,b,c,s,omit,True,extra)==(H,T,P,credit)
    return H,dict(zip(octets.bits,T)),P,credit


@cache
def compare(z,l,u,caps,tag):
    code=check.code_for(tag)
    octets.counts=lambda z,t,j,slot:counts(z,t,j,tag)
    cells=octets.compare(z,l,u,caps,code)
    if z==1:
        lo,hi=check.t.envelope(z,l,u,caps,code)[0]
        assert all(0<=a<=b<=a+6*(b-a)<=1 for a,b in zip(lo,hi))
    return cells


def run(module=check):
    assert set(module.cases)=={tag for tag,_ in module.weights()}
    placements(module.cases)
    check.install()
    octets.check=check.t
    octets.geometry=quarter.geometry
    octets.direct=direct
    expected=[]
    for tag,cert in module.weights():
        code=check.code_for(tag)
        for k in range(3):
            selected=tuple(range(k,9,3))
            assert len(selected)==3
            def rows(kept):
                return Counter(tuple(physical(0,t,j,tag,kept) for t in range(16)) for j in range(9))
            assert rows(selected)==rows((0,3,6))
            stats['thirds']+=1
        p,i,r,f,e=map(int,tag[8:13])
        for n in set(check.core.mixed)|set(check.core.domain(check.cut)[0][1]):
            for x in range(gcd(n,144)):
                ok=check.m.allowed(n,x,code,None,check.cut)
                if n in (198,378,462):ok=x%6==4
                if n==396:ok=x%6==4 and x%4==2*int(tag[7])
                if n==180:ok=x%12==0
                if n==240:ok=x%6==0 and (e==9 or x%16==2*e)
                if n==280:ok=x%4==0 and (p==9 or x%8==2*p)
                if n==336:ok=x%12==4 and (i==9 or x%16==2*i)
                if n==352:ok=x%8==6 and (r==9 or x%16==2*r)
                if n==400:ok=x%2==0 and (f==9 or x%16==2*f)
                if n==420:ok=x%12=={'0':0,'1':4,'2':10}[tag[-1]]
                assert ok==check.allowed(n,x,code,None,check.cut)
                stats['addresses']+=1
        keys=[(k,w) for k,w in cert if k[0]=='p']
        from all296DV import intervals
        omit=tuple(n for n,v in zip((336,352),(i,r)) if v!=9)
        assert omit==check.omitted(tag)
        stats['fees']+=intervals.audit(keys,code,check.allowed,check.position,omit)
        expected.append((tag,len(keys)))
        for key,w in keys:
            _,z,l,u,d,e,f,order=key
            stats['cells']+=compare(z,l,u,(d,e,f),tag)
    print("cases",len(expected),"tests",sum(n for _,n in expected))
    stats['rates']=intervals.direct.cache_info().misses*len(intervals.check.types)
    for k,n in sorted(stats.items()):print(k,n)
    for mode in ("fast","signed"):
        rows=[s.split() for s in (module.here/(mode+".txt")).read_text().splitlines()[1:]]
        assert expected==[(k,int(n)) for k,n,*_ in rows]
        assert all(len(terms)==3 and sum(map(int,terms))==int(v)>0 for k,n,*terms,v in rows)
        print(mode,min((int(v),k) for k,n,*_,v in rows))
    print("PASS")


if __name__=="__main__":run()
