"""Verify all projected positions, physical deletions and sorted strips."""
from collections import Counter
from functools import cache
from itertools import product
from math import gcd
if not __debug__:raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from support101W import audit as previous
from lift270W import audit as joint
from octQ0 import audit as octets
Q=check.Q


def cases():
    codes=Counter()
    for i,e,g,d in product(range(0,8,2),range(8),"FC","GJ"):
        def image(x):
            if x%2==0:x^=i
            if x%4 and (e if e%2 else e^i)>=4 and (e if e%2 else e^i)%4==x%4:x^=4
            return x
        assert image(i)==0 and image(1)%4==1 and image(3)%4==3
        assert all(((a-b)%n==0)==((image(a)-image(b))%n==0)
                  for a,b,n in product(range(16),range(16),(1,2,4,8,16)))
        tag=g+str(image(e))+d
        code=check.code_for(tag)
        r=next(r for r in range(48) if r%16==2*image(e) and r%6==0)
        assert check.allowed(240,r,code,None,check.cut)
        codes[tag]+=1
    assert set(codes)==set(check.tags)
    print("placements",sum(codes.values()),sorted(codes.items()))


def directions(code):
    n=previous.directions(code)
    e=int(code[-3][1])
    for m in set(check.core.mixed)|set(check.core.domain(check.cut)[0][1]):
        g=gcd(m,144)
        actual={r for r in range(g) if check.allowed(m,r,code,None,check.cut)}
        if m==240:assert actual=={r for r in range(0,48,6) if (r-2*e)%16==0}
        else:assert actual=={r for r in range(g) if previous.check.allowed(m,r,code,None,check.cut)}
    return n


@cache
def counts(z,t,j,params):
    tag,slot,case=params
    assert (slot,case)==(9,"101L03")
    a,b,c=previous.counts(z,t,j,(slot,case))
    n,k,d=tag
    at240=(2*t-2*int(k))%gcd(240,32)==(3*j+z)%gcd(240,27)==0
    at270=(3*j+z)%gcd(270,27)==0
    at100=(2*t-2)%gcd(100,32)==0
    r=int(not z)+int(n=="F" and at100)
    s=0
    if at240 and (d=="J" or not at270):a+=1000//gcd(240,125)
    if at270 and at240 and d=="J":s=1000//gcd(240,125)
    elif at270 and at100 and n=="C":s=1000//gcd(100,125)
    elif not at270 and at240 and d=="G":s=1000//gcd(150,125)
    entry=a-s,b,c,s,r
    assert check.position(z,t,j,0,params)==entry
    return entry


@cache
def direct(z,caps,entry):
    if z:return joint.direct(z,caps,entry)
    a,b,c,s,r=entry
    d,e,f=caps
    assert d<=448<=a<=888 and r in (1,2)
    v,p,q=(Q(1000,k*(1000-x)) for k,x in zip((5,7,11),caps))
    U=max(v,min(Q(1),Q(1000-a,1000-d)))
    V=min(Q(1),p*(7-b))
    W=min(Q(1),q*(11-c))
    Y=min(Q(1),p*(6-b))
    T=v*(5-r)/5
    widths={}
    assert max(v,p,q)<1
    for i,j,k in octets.bits:
        if i:xy=Q(1) if j else (V-p)/(1-p)
        elif j:xy=(U-v)/(1-v)
        else:
            width=(U-v-T)*(V-p)+T*(Y-p)
            xy=max(Q(),width)/((1-v)*(1-p))
        widths[i,j,k]=xy if k else xy*(W-q)/(1-q)
    pure=((U-T)*V+T*Y)*W
    credit=Q(max(0,a+s-d)-max(0,a-d),1000-d)
    assert check.cell(0,caps,*entry)==(1-U,tuple(widths.values()),pure,credit)
    return 1-U,widths,pure,credit


def strips(key,code):
    _,z,l,u,d,e,f,order=key
    r,(_,_,union)=check.request(key,code,check.cut)
    if z!=1:
        if z==0:assert l>=2 and r==1+int(code[-3][0]=="F" and u%2)
        return
    plus,plain=union
    v=Q(200,1000-d)
    rows=[]
    for q in range(u,8,2**(l-1)):
        a,b,c,s,single=counts(z,q,0,code[14:])
        U=min(Q(1),Q(1000-a,1000-d))
        T=min(U,(10-single)*v/5)
        assert v<=T<=U
        rows.append((T-v,U-T))
    for k in range(l,5):
        h=2**(4-k)
        for t in (0,1):
            values=sorted((x[t] for x in rows),reverse=True)[h//2:h]
            expected=sum(values)/len(values)
            for j in (0,1):
                assert expected==(plain[j][k-1] if t else 1-v-plus[j][k-1])


if __name__=="__main__":
    check.install()
    octets.geometry=previous.geometry
    octets.check=check.t
    octets.counts=lambda z,t,j,case:counts(z,t,j,code[14:])
    octets.direct=direct
    cases()
    expected=[]
    addresses=cells=0
    for tag,cert in check.weights().items():
        code=check.code_for(tag)
        addresses+=directions(code)
        keys=[k for k,v in cert if k[0]=="p"]
        for key in keys:
            _,z,l,u,d,e,f,order=key
            cells+=octets.compare(z,l,u,(d,e,f),code)
            strips(key,code)
        expected.append((tag,len(keys)))
    print("tests",sum(n for _,n in expected),"projections",addresses,"cells",cells)
    for mode in ("fast","signed"):
        rows=[s.split() for s in (check.here/(mode+".txt")).read_text().splitlines()[1:]]
        assert expected==[(t,int(n)) for t,n,*_ in rows]
        assert all(int(b)+int(c)==int(r)>0 and int(c)>0 for t,n,b,c,r in rows)
        print(mode,min((int(r),t) for t,n,b,c,r in rows))
    print("PASS")
