"""Independent positions, cell factors and signed coefficients in trial F."""
from collections import Counter
from functools import cache
from fractions import Fraction as Q
from math import gcd

if not __debug__:
    raise RuntimeError("Enable assertions")
if __package__:
    from . import check as m
else:
    import check as m
from octQ0 import audit as octets
from quarterDistinctV import audit as prior

binary={10:0,22:0,28:0,30:0,40:2,42:0,60:2,66:0,70:0,88:6,100:2,
        112:0,126:0,150:0,210:0,240:6,250:0,270:0,336:4,352:6}
region={30:0,42:1,60:0,66:1,126:1,150:0,210:1,240:0,270:0,336:1}


def projections():
    n=0
    for label in set(m.core.mixed)|set(m.core.domain(m.cut)[0][1]):
        k=gcd(label,144)
        actual={r for r in range(k) if m.trial.allowed(label,r,m.code,None,m.cut)}
        # The comparison retains the region but forgets any finer ternary digits.
        wanted={x%k for x in range(144)
                if (label not in binary or (x-binary[label])%gcd(label,32)==0)
                and (label not in region or x%3==region[label])}
        assert actual==wanted,(label,actual,wanted)
        n+=k
    return n


@cache
def counts(z,t,j,tag):
    active={n for n,x in binary.items() if (2*t-x)%gcd(n,32)==0
            and (3*j+z-region.get(n,0))%gcd(n,27)==0}
    assert (active&{70,210})==({70,210} if z else {70})
    active-={70,210}
    omit=270 in active
    gone=(active&{100,150}) if omit else set()
    low=[gcd(n,385**3) for n in active-gone]
    assert set(low)<={5,25,125,7,11}
    row=(sum(1000//w for w in low if not w%5),low.count(7),low.count(11),
         40*len(gone),omit,t%2,"F")
    assert row==m.trial.position(z,t,j,0,m.code[14:])
    return row


@cache
def direct(z,caps,entry):
    a,b,c,s,omit,odd,_=entry
    d,e,f=caps
    v,r,w=(Q(1000,p*(1000-cap)) for p,cap in zip((5,7,11),caps))
    assert 0<max(v,r,w)<1 and (not z or 2*r<=1)
    M=max(Q(),min(Q(1),Q(1000-a,1000-d)))
    U=max(M,v)
    V=min(Q(1),r*(7-b))
    W=min(Q(1),w*(11-c))
    Y=min(V,r*(7-b-(0 if omit else 1+z)))
    low=208+240*(not z)+odd*(40+200*(not z))
    unsuppressed=5-(1-z+odd)
    target=unsuppressed*v/5 if d<=low else max(v/5,v-max(0,d-a)*v/200)
    if a>=880:target=U
    widths={}
    for i,j,k in octets.bits:
        if i:xy=Q(1) if j else (V-r)/(1-r)
        elif j:xy=(U-v)/(1-v)
        else:
            q=(U-v-target)*(V-r)+target*(Y-r)
            xy=max(Q(),q)/((1-v)*(1-r))
        widths[i,j,k]=(xy if k else xy*(W-w)/(1-w)) if M else Q()
    pure=(max(Q(),M-target)*V+min(M,target)*Y)*W
    credit=Q(max(0,a+s-d)-max(0,a-d)+max(0,a-1000),1000-d)
    assert m.trial.cell(z,caps,*entry)==(1-U,tuple(widths[k] for k in octets.bits),pure,credit)
    return 1-U,widths,pure,credit


def retained(l,u,caps):
    d,e,f=caps
    _,high,_=m.factors(0,l,u,caps,m.code)
    v,r,w=(Q(1000,p*(1000-cap)) for p,cap in zip((5,7,11),caps))
    # Charge all of the surviving mass with one column at 7.
    for (bits,k,outer),value in high.items():
        i,j,h=bits
        vals=[]
        for t in range(u,16,2**(l-1)):
            a,b,c,*_=counts(0,t,1,None)
            assert a==888 and b==0
            left7=min(1,(6*r-r)/(1-r))
            left11=min(1,((11-c)*w-w)/(1-w))
            vals.append((1 if j else left7)*(1 if h else left11))
        # The top binary band uses the larger of its two sixteenths.
        vals.sort(reverse=True)
        if k==4:vpos=vals[0]
        else:
            assert k==3 and len(vals)==4
            vpos=sum(vals[2:],Q())/2
        if outer:vpos*=Q(5,6)
        clipped=Q(112,1000-d)
        assert v/5<clipped<v
        correction=(clipped-v)/(1-v)
        assert value==(vpos if i else correction*vpos),(bits,k,outer,l,u,caps,value,vpos,correction)
    return len(high)


if __name__=="__main__":
    m.install()
    octets.geometry=prior.geometry
    octets.check=m.t
    octets.counts=counts
    octets.direct=direct
    print("projected residues",projections())
    physical=n=0
    shortened=Counter()
    for key,v in m.trial.weights()["F"]:
        if key[0]!="p":continue
        _,z,l,u,d,e,f,order=key
        physical+=octets.compare(z,l,u,(d,e,f),m.code)
        if z>=2:continue
        fixed,(region_id,r,job)=m.request(key,m.code,m.cut)
        assert z==region_id and l>=2
        expected={10,30,40 if u%4==1 else 240,60,100,150,250,270}
        if z==0 and l>=3 and (u%4==1 or (u==3 and l==4)):
            assert set(fixed)==expected
            shortened[l,u]+=1
            n+=retained(l,u,(d,e,f))
        else:
            assert not fixed
        for t in range(u,16,2**(l-1)):
            a=min(counts(z,t,j,None)[0] for j in range(9))
            assert not r or d<=a
    print("physical cells with multiplicity",physical)
    print("shortened",sorted(shortened.items()))
    print("high coefficients with multiplicity",n)
    print("PASS")
