"""Check the simultaneous placements, deleted lengths and both rank profiles."""
from collections import Counter
from functools import cache
from itertools import product
from math import gcd
if not __debug__:raise RuntimeError('Assertions required')
if __package__:
    from . import check
else:
    import check
from support101W import audit as previous
from meetDistinctV.audit import direct as old
from meetDistinctV.reviewMeet import test
from octQ0 import audit as octets
Q=check.Q


@cache
def counts(z,t,j,params):
    tag,slot,case=params
    a,b,c=previous.counts(z,t,j,(slot,case))
    ninth=(3*j+z)%gcd(270,27)==0
    remove=0
    if ninth and tag[0]=="C" and (2*t-2)%gcd(100,32)==0:
        remove=1000//gcd(125,100)
    width=1000//gcd(70,125)
    if tag[0]=="F":width-=1000//gcd(150,125)
    elif not j:width=0
    assert check.position(z,t,j,0,params)==(a-remove,b,c,remove,width)
    return a-remove,b,c,remove,width


@cache
def direct(z,caps,entry):
    a,b,c,s,length=entry
    H,widths,pure,_=old(z,caps,(a,b,c))
    if z:return H,widths,pure,Q()
    d,e,f=caps
    assert a>=d
    v,r,w=(Q(1000,p*(1000-x)) for p,x in zip((5,7,11),caps))
    U,V,W=1-H,min(1,r*(7-b)),min(1,w*(11-c))
    Y=min(1,r*(6-b))
    if length<200:
        T=v*length/200
        pure=((U-T)*V+T*Y)*W
        widths=dict(widths)
        for k in (0,1):
            value=max(0,(U-v)*(Y-r)+(U-v-T)*(V-Y))/((1-v)*(1-r))
            widths[0,0,k]=value*(1 if k else (W-w)/(1-w))
    credit=Q(a+s-d,1000-d)-Q(a-d,1000-d)
    assert check.cell(z,caps,*entry)==(H,tuple(widths[k] for k in octets.bits),pure,credit)
    return H,widths,pure,credit


if __name__=="__main__":
    check.install()
    octets.geometry=previous.geometry
    octets.check=check.t
    octets.counts=lambda z,t,j,case:counts(z,t,j,code[14:])
    octets.direct=direct
    previous.cases()
    expected=[]
    profiles=set()
    addresses=cells=0
    for tag,cert in check.weights().items():
        code=check.code_for(tag)
        addresses+=previous.directions(code)
        keys=[k for k,v in cert if k[0]=="p"]
        for key in keys:
            _,z,l,u,d,e,f,order=key
            cells+=octets.compare(z,l,u,(d,e,f),code)
            previous.previous.strips(key,code)
            assert check.request(key,code,check.cut)[0]==("-" if z else "F" if tag[0]=="F" else "T")
            if z==1:
                for t,j in product(range(u,16,2**(l-1)),range(9)):
                    profiles.add(((d,e,f),*counts(z,t,j,code[14:])[:3]))
        expected.append((tag,len(keys)))
    print("tests",sum(n for _,n in expected),"projections",addresses,"cells",cells)
    print("event profiles",len(profiles),"endpoints",sum(test(*p)[0] for p in sorted(profiles)))
    for mode in ("fast","signed"):
        rows=[s.split() for s in (check.here/(mode+".txt")).read_text().splitlines()[1:]]
        assert expected==[(t,int(n)) for t,n,*_ in rows]
        assert all(int(b)+int(c)==int(r)>0 and (int(c)>0)==(t[0]=="C") for t,n,b,c,r in rows)
        print(mode,min((int(r),t) for t,n,b,c,r in rows))
    print("PASS")
