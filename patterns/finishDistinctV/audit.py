"""Audit transports, residual lifts, charge factors and both strip matrices."""
from collections import Counter
from functools import cache
from itertools import product
from math import gcd

if __package__:
    from . import check
else:
    import check
from quarterDistinctV import audit as previous
from octQ0 import audit as octets
Q=check.Q

if not __debug__:
    raise RuntimeError("Enable assertions")


def cases():
    codes=Counter()
    # Digits of 10,30,40,60,F numbered 0,1,2,3,4.
    for h,d,j,i,k,slot in product((1,4),(1,2,3,4),range(9),range(0,8,2),
                                  range(0,8,2),range(32)):
        if d==2:s="D"
        elif d==4:s="L"
        elif d in (3,h):s="R"
        else:
            assert h==4 and d==1
            s="F"
        split=s in ("L","F")
        inside=split and slot%8==6
        if split:s+=("i" if inside else "o")
        even=i
        move=(slot//2)^3 if inside else 0
        assert move%4==0
        def perm(t):
            if t%2:return t if t%4==1 else t^move
            t^=even
            if (k^even)==6 and t%4==2:t^=4
            return t
        image=[perm(t) for t in range(16)]
        transport(tuple(image))
        assert image[i]==0 and image[k] in (0,2,4)
        assert not inside or image[slot//2]==3
        if s=="Fi":s+=str(image[k])
        tag=("B" if j%3==0 else "C")+s
        code=check.code_for(tag)
        assert code[0]!=code[1] and code[4:7]==(0,0,0)
        for m,r in ((352,slot if slot%2 else 2*image[slot//2]),(88,6),
                    (112,0),(336,(2*image[k])%16+16*((1-2*image[k])%3))):
            assert check.allowed(m,r,code,None,check.cut)
        codes[tag]+=1
    assert set(codes)==set(check.weights())
    print("placements",sum(codes.values()),sorted(codes.items()))


@cache
def transport(image):
    assert all(((a-b)%n==0)==((image[a]-image[b])%n==0)
               for a,b,n in product(range(16),range(16),(1,2,4,8,16)))
    assert image[1]==1 and image[3]%4==3


def directions(code):
    n=previous.directions(code)
    tag=code[-2]
    for m in set(check.core.mixed)|set(check.core.domain(check.cut)[0][1]):
        g=gcd(m,144)
        actual={r for r in range(g) if check.allowed(m,r,code,None,check.cut)}
        if m==352 and 'i' in tag:assert actual=={6}
        elif m==352 and 'o' in tag:assert actual==set(range(16))-{6,14}
        elif m==336 and len(tag)==3:
            assert actual=={x for x in range(4,48,6) if x//2%8==int(tag[-1])}
        else:assert actual=={r for r in range(g) if check.prev.allowed(m,r,code,None,check.cut)}
    return n


@cache
def counts(z,t,j,tag):
    code=check.code_for(tag)
    a,b,c=previous.counts(z,t,j,code[-1])
    c+=int("i" in tag and 2*t%32==6)
    if z and len(tag)==4:b+=int(2*t%16==2*int(tag[-1]))
    mark=5 if not z else 10
    debit=0
    if not z:
        if t%2:mark=0
    else:
        row=j==int(tag[0]=="C")
        active={x for x in range(25) if x%5 in (3,4)}
        if row and tag[1]=="R":
            for digit in (3,4):
                assert len({x for x in active if x%5!=digit})==5
            mark=5
        if row and tag[1]=='D' and t%4==1:debit=200
        if row and tag[1]=='L' and t%2:debit=40
        if tag[1]=='F' and t%2:
            for x in range(4,25,5):assert len(active-{x})==9
            mark=9
    entry=a-debit,b,c,debit,mark
    assert entry==check.position(z,t,j,0,code[14:])
    return entry


@cache
def direct(z,caps,entry):
    a,b,c,s,k=entry
    d,e,f=caps
    assert d<=a
    v,r,t=[Q(1000,p*(1000-x)) for p,x in zip((5,7,11),caps)]
    U=max(v,(1000-a)*v/200)
    V,W=min(Q(1),r*(7-b)),min(Q(1),t*(11-c))
    Y=min(Q(1),r*(6-b))
    L=k*v/5
    M=(1000-a)*v/200
    outside=max(Q(),U-L)
    widths={}
    for bits in octets.bits:
        i,j,h=bits
        xy=Q(1)
        if not i and v<1:xy*=(U-v)/(1-v)
        if not j and r<1:xy*=(V-r)/(1-r)
        if not i and not j and v<1 and r<1:
            xy=max(Q(),(U-v)*(Y-r)+(outside-v)*(V-Y))/((1-v)*(1-r))
        if not h and t<1:xy*=(W-t)/(1-t)
        widths[bits]=xy
    pure=(max(Q(),M-L)*V+min(M,L)*Y)*W
    credit=Q(max(0,a+s-d)-max(0,a-d),1000-d)
    assert check.cell(z,caps,*entry)==(1-U,tuple(widths[k] for k in octets.bits),pure,credit)
    return 1-U,widths,pure,credit


def strips(key,code,tag):
    _,z,l,u,d,e,f,order=key
    omit,(zone,job,src)=check.request(key,code,check.cut)
    assert zone==z
    if z!=1:
        if z==0:
            assert l>=2
            assert {t%2 for t in range(u,16,2**(l-1))}=={int(omit)}
            if omit:assert order[-1]==70
        return
    assert not omit
    plus,plain=src
    v=Q(200,1000-d)
    rows=[]
    for row in range(9):
        r=[]
        for t in range(u,8,2**(l-1)):
            data=counts(z,t,row,tag)
            m=Q(1000-data[0],1000-d)
            mark=Q(40*data[-1],1000-d)
            r.append((min(mark,m)-v,max(0,m-mark)))
        rows.append(r)
    for h,table in enumerate((plus,plain)):
        # Sort the two physical products independently, first by column
        # and then by row at each individual column before taking means.
        byrow=[sorted((x[h] for x in r),reverse=True) for r in rows]
        for a in range(l,5):
            n=2**(4-a)
            cols=[sorted(col,reverse=True) for col in zip(*[r[n//2:n] for r in byrow])]
            assert all(col[0]==col[2] and min(col)>=0 for col in cols)
            for b in (0,1):
                vals=[x for col in cols for x in (col[:3] if b==0 else col[3:])]
                mean=octets.mean(vals)
                assert table[b][a-1]==(mean if h else 1-v-mean)


def run():
    check.install()
    octets.geometry=previous.geometry
    octets.check=check.prev.t
    octets.direct=direct
    cases()
    full=locations=0
    records=Counter()
    expected=[]
    for tag,cert in check.weights().items():
        code=check.code_for(tag)
        locations+=directions(code)
        octets.counts=lambda z,t,j,old:counts(z,t,j,tag)
        keys=[k for k,v in cert if k[0]=="p"]
        records.update(k[0] for k,v in cert)
        for key in keys:
            _,z,l,u,d,e,f,order=key
            full+=octets.compare(z,l,u,(d,e,f),code)
            strips(key,code,tag)
        expected.append((tag,len(keys)))
        print(tag,len(keys),"omissions",sum(k[1]==0 and k[3]%2 for k in keys))
    print("projections",locations,"physical cells with multiplicity",full)
    print("records",sorted(records.items()))
    for mode in ("fast","signed"):
        path=check.here/(mode+".txt")
        rows=[s.split() for s in path.read_text().splitlines()[1:]]
        assert expected==[(t,int(n)) for t,n,x,y,r in rows]
        print(mode,min((int(r),t) for t,n,x,y,r in rows))
        assert all(int(x)+int(y)==int(r)>0 for t,n,x,y,r in rows)
    print("PASS")


if __name__=="__main__":
    run()
