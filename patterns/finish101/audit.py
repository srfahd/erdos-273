"""Independent CRT projections, branch enumeration and physical credit check."""

from collections import Counter
from types import SimpleNamespace
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import gcd
import gzip
import json

if __package__:
    from . import check
else:
    import check
from octQ0 import audit as octets

if not __debug__:
    raise RuntimeError("Enable assertions")


def directions(code,cut):
    tag=code[-1]
    binary = {10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,0),70:(2,0),
              88:(8,6),100:(4,2),112:(16,0),250:(2,0),352:(32,6)}
    zones = {30:{0},42:{4},60:{0},66:{4},126:{4},150:{0},210:{4},270:{0}}
    other=set(range(6))-{4}
    zones[330]=other if tag=="X" else {4}
    if tag!="X":
        zones[198]=other if tag=="Y" else {4}
    if tag=="Z":
        zones[396]=other
    if len(tag)==2:
        zones[396]={4}
        binary[396]=(4,2*int(tag[0]))
    labels=set(check.core.mixed)|set(check.core.domain(cut)[0][1])
    assert not labels.intersection((96,108,162,192,256,486))
    assert set(binary)|set(zones)<=labels
    total=0
    for m in sorted(labels):
        g=gcd(144,m)
        d,a=binary.get(m,(1,0))
        expected={x%g for x in range(a,288,d) if x%6 in zones.get(m,range(6))}
        assert expected=={i for i in range(g) if check.allowed(m,i,code,None,cut)}
        total+=g
    return total


@cache
def counts(z,t,j,tag):
    dest={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),
          60:(0,0),66:(0,1),88:(6,0),100:(2,0),112:(0,0),126:(0,1),
          150:(0,0),250:(0,0),270:(0,0),352:(6,0)}
    if tag!="X":
        dest[330]=(0,1)
    if tag=="G":
        dest[198]=(0,1)
    if len(tag)==2:
        dest[198]=(0,4)
        dest[396]=(2*int(tag[0]),1+3*int(tag[1]))
    active={m for m,(x,y) in dest.items()
            if (2*t-x)%gcd(m,32)==0 and (3*j+z-y)%gcd(m,27)==0}
    low=[gcd(385**3,m) for m in active-{330}]
    assert set(low)<={5,25,125,7,11}
    row=sum(1000//w for w in low if w%5==0),low.count(7),low.count(11),int(330 in active)
    assert row==check.position(z,t,j,0,check.code_for(tag)[14:])
    return row


@cache
def direct(z,caps,entry):
    a,b,c,l=entry
    d,e,f=(Q(x,1000) for x in caps)
    v,r,s=(1/(p*(1-x)) for p,x in zip((5,7,11),(d,e,f)))
    U=min(Q(1),5*v*(1-Q(min(a,800),1000)))
    V=min(Q(1),r*(7-b))
    W=min(Q(1),s*(11-c))
    Y=min(Q(1),r*(7-b-2*z))
    Z=min(Q(1),s*(11-c-l))
    assert V>=Y>=r and W>=Z>=s
    spare=max(0,d-Q(a,1000))
    w=max(v/5,v-spare/(1-d))
    w2=max(v/5,v-max(0,spare-Q(4,25))/(1-d))
    def total(x,y,t,k,h):
        return x*(y-k)*(t-h)+(x-w)*k*(t-h)+(x-v)*y*h
    pure=total(U,V,W,V-Y,W-Z)
    widths={}
    for i,j,k in octets.bits:
        if i or not (1-v)*(1-r)*(1-s):
            p=Q(1)
            for bit,m,u in zip((i,j,k),(U,V,W),(v,r,s)):
                if not bit and u!=1:p*=(m-u)/(1-u)
        else:
            width=total(U-v,(1 if j else V)-r,(1 if k else W)-s,
                        0 if j else V-Y,0 if k else W-Z)
            p=max(Q(),width)/((1-v)*(1-r)*(1-s))
        widths[i,j,k]=p
    credit=Q()
    if z:
        a1=w*(V-Y)
        if 2*r>1:
            a1+=(w2-w)*(V-min(Q(1),r*(6-b)))
        credit=(1-W)*(U*(1-V)+a1)+(1-V)*v*(W-Z)
    assert check.cell(z,caps,*entry)==(
        1-U,tuple(widths[k] for k in octets.bits),pure,credit)
    return 1-U,widths,pure,credit


def geometry(z,l,u):
    shape,_=check.core.geometry(z,l,u,check.cut)
    if z<2:
        assert shape==((256>>l,)*81,5)
    elif z==3:
        assert shape==((35,)*(26+(check.cut=="555T"))+(3,)*27,5)
    else:
        assert z==5 and shape==((47,)*(42-(check.cut=="555T")),5)


def classify(a,b,c):
    if a!=1:return "X"
    if b<0:return "Y"
    if b==0:return "G"
    if c<0:return "Z"
    h,t=divmod(c,3)
    if b==2 and t:t=3-t
    return str(h)+str(t)


def run():
    check.install()
    octets.geometry=geometry
    octets.check=SimpleNamespace(envelope=check.prev.t.envelope)
    octets.counts=counts
    octets.direct=direct
    cases=Counter(classify(*x) for x in product((0,1),range(-1,3),range(-1,6)))
    assert set(cases)==set(check.tags)
    print("placements",sorted(cases.items()))
    records=Counter()
    locations=full=omissions=grouped=0
    expected=[]
    for tag in check.tags:
        code=check.code_for(tag)
        assert code[0]!=code[1]
        locations+=directions(code,check.cut)
        path=check.here/(tag+".gz") if check.cut=="555T" else check.source(tag)
        cert=json.load(gzip.open(path))
        keys=[(k,v) for k,v in cert if k[0]=="p"]
        records.update(k[0] for k,v in cert)
        active=0
        credit=Q()
        for key,v in keys:
            _,z,l,u,d,e,f,order=key
            full+=octets.compare(z,l,u,(d,e,f),code)
            req=check.d.request(key,code,check.cut)
            assert req[0]==z and req[1][1]==(z==1 and 2000<=7*(1000-e))
            omissions+=int(z==0)
            active+=req[1][1]
            credit+=v*check.prev.t.envelope(z,l,u,(d,e,f),code)[3]
        grouped+=active
        expected.append((tag,len(keys),active,credit*10**15//sum(v for k,v in keys)))
    print("projections",locations,"physical cells with multiplicity",full)
    print("records",sorted(records.items()))
    print("omissions",omissions,"grouped",grouped)
    for mode in ("fast","signed"):
        path=check.here/(mode+".txt")
        rows=[s.split() for s in path.read_text().splitlines()[1:]]
        assert expected==[(t,int(n),int(g),int(e)) for t,n,g,a,e,m in rows]
        assert all(int(a)+int(e)==int(m)>0 for t,n,g,a,e,m in rows)
        print(mode,min((int(m),t) for t,n,g,a,e,m in rows))
    print("PASS")


if __name__=="__main__":
    run()
