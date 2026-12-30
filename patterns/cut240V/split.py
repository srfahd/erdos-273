"""Check prices by inserting the compressed interval boundary directly."""
from math import lcm
from fractions import Fraction as Q
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
if __package__:
    from . import check as C
else:
    import check as C
from row270 import sieve as R
C.install()
assert sys.argv[3:]==['--signed']
count=pricecount=diff=0
for tag,cert in C.weights().items():
    code=C.code_for(tag)
    for k,t in cert:
        if k[0]!='p' or k[1]!=0 or not tag.endswith('S'):continue
        _,z,l,u,d,e,f,order=k
        domains=[i for i in range(8) if i%2**(l-1)==u]
        width=Q(sum(i%2==0 and i!=int(tag[0]) for i in domains),16)
        depth,data=C.request(k,code,C.cut)
        if not width:
            assert not depth
            continue
        if width==Q(len(domains),16):continue
        z,(job,_,_),_=data
        shape,caps,order,bands=job
        factor=lcm(*(x.denominator for line in bands for x in line),2)
        price=R.experiment(caps,5,0)
        events=[]
        for (a,b),(n,_) in R.histogram(shape,R.A,R.J).items():
            allowed={m:t[2:] for m,t in C.core.mixed.items() if t[0]<=a and t[1]<=b}
            assert allowed[70]==(1,1,0) and a>=l
            without={m:v for m,v in allowed.items() if m!=70}
            # Fraction of exact rank occupied by the compressed interval for 70.
            share=min(1,max(0,2**(a+1)*width-1))
            for q,row in ((share,allowed),(1-share,without)):
                if not q:continue
                assert (factor*Q(q)).denominator==1
                events.append((int(n*factor*q),row))
            reduction=bands[int(b==1)][min(a,4)-1]
            if reduction:
                events.append((-int(n*factor*reduction),{m:v for m,v in allowed.items() if v[0]==0}))
        ordinary={m:(v+factor-1)//factor for m,v in price(order,events).items()}
        actual=C.price((depth,data))
        assert all(ordinary[m]<=actual[m]<=ordinary[m]+1 for m in order)
        diff+=sum(ordinary[m]!=actual[m] for m in order)
        pricecount+=len(order)
        count+=1
assert count==35 and pricecount==18095
print('PASS',count,pricecount,diff)
