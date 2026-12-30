"""The fixed binary strip of 112 on the trace of 150."""
from audit import capacity, fills, groups, ways
from itertools import combinations, product
from math import gcd
from audit import S

if not __debug__:
    raise RuntimeError("Enable assertions")


def extra(profile):
    b,t,w,a,c,n=profile
    return b,t,w,a+1,c,n


def short(profile):
    # At digit zero the class at 112 covers one of the two eighths.
    # Place any global binary strip on the other eighth. A cover with
    # both global strips works automatically.
    b,t,w,a,c,n=profile
    if b==2:return True
    u,v=2-b,3-t
    if u==1:return fills(u,v,5,(w,a,c,n))
    for k in ways(1,v):
        tail=tuple(x-y for x,y in zip((w,a,c,n),k,strict=True))
        if min(tail)>=0 and fills(2,v,5,tail):return True
    return False


# On 210 write j modulo 8, 3 and 5 for eighth, third and lift.
trace={ (j%8,j%3,j%5):j for j in range(120) }
assert len(trace)==120


def jobs(stock,q):
    work={1008:(q,1,0)}
    if {630,2520}<=stock:
        work.update({630:(q,0,0),2520:(q,2,0)})
        for h,m in enumerate(sorted(stock-work.keys())[:5]):
            work[m]=(q+4,1,h)
        assert len(stock-work.keys())==1 and 630//gcd(630,210)==3
    else:
        first,=(stock & {630,2520})
        work.update({first:(q,0,0),700:(q,0,0),1050:(q,0,1),
                     4200:(q,0,2),2800:(q+4,0,3),1800:(q,1,4),
                     6300:(q,2,3),12600:(q,2,4)})
        assert work.keys()==stock
        assert tuple(m//gcd(m,210) for m in (700,1050,6300))==(10,5,30)
    assert work.keys()<=stock
    hits={m:{j for j in range(120) if (210*(j-trace[pos]))%m==0}
          for m,pos in work.items()}
    assert all(any(j in h for h in hits.values()) for j in range(120) if j%4==q)
    # Check the strips used in the other quarters before permuting
    # thirds and lifts to hit the desired private residues.
    for j in range(120):
        if 2520 in work and 630 in work:
            assert (j in hits[630])==(j%3==0)
        else:
            assert (j in hits[1050])==(j%5==1)
            assert (j in hits[700])==(j%2==q%2 and j%5==0)
            assert (j in hits[6300])==(j%2==q%2 and j%5==3 and j%3==2)


def trace_covers(tight):
    stocks=[set(v) for v in combinations(sorted(S-{112,180,280,336,420}),9)
            if tuple(len(set(v)&set(g)) for g in groups) in tight]
    exceptional=0
    for stock in stocks:
        assert 1008 in stock
        if not {630,2520}<=stock:exceptional+=1
        for q in range(4):jobs(stock,q)
    assert exceptional==2
    print("inventories",len(stocks),"exceptional",exceptional,"quarter covers",4*len(stocks))


def check_distinct():
    required={112,280,336,420}
    bounds=tuple(len(set(g)-required) for g in groups)
    assert bounds==(2,2,3,1,4,1)
    profiles=list(product(*(range(k+1) for k in bounds)))
    remaining=[]
    for p in profiles:
        eliminates=short(p)
        assert eliminates==(capacity(extra(p))==6)
        if not eliminates:remaining.append(p)
    high=max(map(sum,remaining))
    assert high==9
    tight=[p for p in remaining if sum(p)==high]
    print("absence profiles",len(profiles),"passing the enlarged capacity test",len(remaining))
    print("maximum absent",high,"minimum present",17-high)
    assert len(tight)==8 and all(p[-1] and p[1]<=1 for p in tight)
    for p in tight:print("eight present",p)
    trace_covers(tight)
    print("PASS")


if __name__=="__main__":
    check_distinct()
