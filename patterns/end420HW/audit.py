"""Verify the binary and ternary transports, projections, strips and pair bounds."""
from collections import Counter
from functools import cache
from itertools import product
from math import gcd
if not __debug__:raise RuntimeError('Assertions required')
if __package__:
    from . import check,event
else:
    import check,event
from support101W import audit as previous
from octQ0 import audit as octets
Q=check.Q


@cache
def binary(x,i):
    a=x^3
    image=tuple(t^(a if t%4==3 else 4 if t%4==2 and i==6 else 0) for t in range(16))
    assert image[0]==0 and image[x]==3 and all(image[t]%4==t%4 for t in range(16))
    assert all(((a-b)%n==0)==((image[a]-image[b])%n==0)
               for a,b,n in product(range(16),range(16),(1,2,4,8,16)))
    return image


@cache
def ternary(y,w,u):
    swap=(y or w)==2
    def move(n):
        low=n%3
        high=n//3
        if n%3==u%3:high=(high-u//3)%3
        if low and swap:low=3-low
        return high*3+low
    image=tuple(map(move,range(9)))
    assert image[0]%3==0 and image[u] in (0,1,2)
    assert all(((a-b)%n==0)==((image[a]-image[b])%n==0)
               for a,b,n in product(range(9),range(9),(1,3,9)))
    return image


def cases():
    codes=Counter()
    for x,e,i,h,y,p,u,q in product(range(3,16,4),(3,7),range(0,8,2),range(2),
                                    range(3),range(3),range(9),(0,2)):
        move=binary(x,i)
        perm=ternary(y,p,u)
        y1=perm[y]%3
        p1=perm[p]%3
        # If both marked thirds agree away from 0, the ninth of 378
        # can be placed at 0 only when it belongs to the third of 126.
        slot=move[i]%8 if h and (y1 or p1) else 9
        prefix=f"{move[e]%8}{slot}{h}"
        if not h:
            suffix=f"{y1}999"
        elif not (y1==p1==1):
            suffix=f"{y1}{p1}99"
        else:
            assert (perm[u]==0)==(u%3==0)
            suffix="1189" if perm[u] else "1109"
        tag=prefix+suffix
        code=check.code_for(tag)
        for n,t,z in ((336,move[i],4),(240,move[e],0),(280,q,0),(352,move[x],0),
                      (420,0,4),(396,h,4)):
            g=gcd(144,n)
            x1=next(r for r in range(48) if r%16==2*t%16 and r%6==z)
            assert check.allowed(n,x1%g,code,None,check.cut)
        codes[tag]+=1
    assert set(codes)==set(check.tags) and len(check.tags)==36
    print("placements",sum(codes.values()),"cases",len(codes))
    print(sorted(codes.items()))


def directions(code):
    n=previous.directions(code)
    e,i,h,y,p,u,q=map(int,code[-3])
    for m in set(check.core.mixed)|set(check.core.domain(check.cut)[0][1]):
        g=gcd(m,144)
        actual={r for r in range(g) if check.allowed(m,r,code,None,check.cut)}
        if m==240:expected={r for r in range(0,48,6) if (r-2*e)%16==0}
        elif m==280:expected={2*q} if q!=9 else {0,4}
        elif m==352:expected={6}
        elif m==396:expected=set(range(4+6*h,36,12))
        elif m==420:expected={4}
        else:expected={r for r in range(g) if previous.check.allowed(m,r,code,None,check.cut)}
        assert actual==expected,(m,actual,expected)
    return n


@cache
def counts(z,t,j,params):
    tag,i,case=params
    e,k,h,y,p,u,q=map(int,tag)
    assert case=="101L03" and i==k
    a,b,c=previous.counts(z,t,j,(i,case))
    def hit(n,r,w):
        return (2*t-2*r)%gcd(32,n)==0 and (3*j+z-w)%gcd(27,n)==0
    if hit(240,e,0):a+=1000//gcd(240,125)
    if hit(352,3,0):c+=1
    if y!=9 and hit(198,0,1+3*y):c+=1
    if p!=9 and hit(396,h,1+3*p):c+=1
    if u==0 and hit(378,0,1):b+=1
    width=0 if hit(270,0,0) else 200
    mode="P"
    if hit(420,0,1) and b<=4:mode="U"
    assert q==9
    assert b<=6 and c<=6
    row=a,min(5,b),c,0,width,mode
    assert check.position(z,t,j,0,params)==row
    return row


seen={}


@cache
def direct(z,caps,entry):
    seen[z,caps,entry]=event.test(z,caps,entry)
    H,coeff,pure,credit=check.cell(z,caps,*entry)
    return H,dict(zip(octets.bits,coeff)),pure,credit


def strips(key,code):
    _,z,l,u,d,e,f,order=key
    how,(_,_,union)=check.request(key,code,check.cut)
    if z!=1:
        assert how==("T" if not z else 0)
        return
    _,_,h,y,p,j,q=map(int,code[-3])
    assert f<=364
    ts=[t for t in range(16) if 2*t%2**l==2*u]
    merge198=p!=9 and y!=p and all((t-h)%2==0 for t in ts)
    merge126=j==8
    assert how==merge198+2*merge126 and how!=3
    if merge198:
        assert len({r for r in range(9) if r%3 in (y,p)})==6
    if merge126:
        assert all(len({r for r in range(9) if r%3==0 or r==u})==4 for u in range(9) if u%3)
    plus,plain=union
    assert plus[0]==plus[1] and plain[0]==plain[1]
    r=Q(200,1000-d)
    rows=[]
    for t in ts:
        a=counts(z,t,0,code[14:])[0]
        U=min(Q(1),Q(1000-a,1000-d))
        T=min(U,2*r)
        assert r<=T<=U
        rows.append((T-r,U-T))
    for k in range(l,5):
        h=2**(5-k)
        for t in (0,1):
            values=sorted((x[t] for x in rows),reverse=True)[(h//2 if k<4 else 0):h]
            expected=sum(values)/len(values)
            assert expected==(plain[0][k-1] if t else 1-r-plus[0][k-1])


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
    print("event profiles",len(seen),"endpoints",sum(seen.values()))
    for mode in ("fast","signed"):
        rows=[s.split() for s in (check.here/(mode+".txt")).read_text().splitlines()[1:]]
        assert expected==[(t,int(n)) for t,n,*_ in rows]
        for tag,n,*values in rows:
            a,b,c,r=map(int,values)
            assert b>=0 and c>=0 and a+b+c==r>0
        print(mode,min((int(r[-1]),r[0]) for r in rows))
    print("PASS")
