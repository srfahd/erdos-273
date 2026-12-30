"""Independent counts, physical coefficients and high corner expansions."""
from collections import Counter,defaultdict
from fractions import Fraction as Q
from itertools import product
from math import gcd,lcm,ceil
if not __debug__:
    raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from markSmall60V import audit as first
from batch420DV import audit as prior

core=check.core
m=check.m
P=check.P


def verify(stage):
    z,shape=check.shapes[stage]
    current,fees=core.geometry(z,1,0,check.cut)
    assert shape==current
    raw={(x,y) for y,w in enumerate(shape[0]) for x in range(w)}
    assert len(raw)=={'N':1053,'R':1974,'C':1968}[stage]
    # The upper price of a pure modulus is its compressed intersection.
    for d,cost in fees.items():
        w=256//gcd(d,256)
        h=243//gcd(d,243)
        total=sum(x<w and y<h for x,y in raw)
        assert cost==ceil(Q(total*core.S,lcm(d,P)))
    # Enumerate the fine rank blocks of a half, then take the
    # averages and the three maxima within each capped block.
    def rank(x,p,k):
        return max(i for i in range(k+1) if x<p**(k-i))
    col=[rank(x,2,8) for x in range(128)]
    row=[rank(y,3,5) for y in range(243)]
    count=Counter((col[x],row[y]) for x,y in raw)
    area=Counter(product(col,row))
    assert {k:(n,area[k]) for k,n in count.items()}==core.histogram(shape,8,5)
    groups=defaultdict(list)
    for i,j in area:groups[min(i,4),min(j,2)].append((i,j))
    matrix=Counter()
    for (a,b),block in groups.items():
        size=sum(area[k] for k in block)
        for h,t in product(range(1+(a==4)),range(1+(b==2))):
            used,total=Counter(),Counter()
            for i,j in block:
                total[i*h,j*t]+=area[i,j]
                used[i*h,j*t]+=count[i,j]
            v=size*max(Q(used[q],n) for q,n in total.items())
            for x,y in product(range(h+1),range(t+1)):
                matrix[min(a,3)+x,min(b,1)+y]+=(-1)**(x+y+h+t)*v
    F=core.refined_profile(shape)
    for k,block in groups.items():
        assert F[k]*sum(area[j] for j in block)==matrix[k]
    print(stage,'area',len(raw),'pure fees',len(fees),'fine blocks',len(count),'capped blocks',len(groups))


def run():
    old=check.install()
    tags=labels=cells=tests=0
    events=Counter()
    for stage in check.shapes:
        check.restore(old,stage)
        verify(stage)
        for tag,cert in check.weights(stage):
            tags+=1
            code=m.code_for(tag)
            for n in set(core.mixed)|set(core.domain(check.cut)[0][1]):
                d,A=check.prior.first.support().get(n,(1,{0}))
                for r in range(gcd(n,144)):
                    expected=m.allowed(n,r,code,None,check.cut) and r%d in A
                    if n in (198,462):expected &= r%6==4
                    if n==336:expected &= r%16!=2*int(tag[-1])
                    assert check.allowed(n,r,code,None,check.cut)==expected
                    labels+=1
            for key,weight in cert:
                if key[0]!='p':continue
                _,z,l,u,d,e,f,order=key
                tests+=1
                if z>=3:continue
                for t,j in product(range(u,16,2**(l-1)),range(9)):
                    a,b,c,s,omit=prior.physical(tag,z,t,j)
                    entry=a,b,c,s,omit
                    assert m.position(z,t,j,0,code[14:])==(*entry,False)
                    events[z,(d,e,f),entry]+=1
                    cells+=1
    for z,caps,entry in events:
        a,b,c,s,omit=entry
        result=check.cell(z,caps,*entry,False)
        if z:
            assert result[:3]==prior.coefficients(z,caps,a,b,c,0,True)
            assert result[3]==0
        else:
            H,W,p,credit=first.direct(z,caps,entry)
            assert result==(H,tuple(W[k] for k in prior.bits),p,credit)
    print('cases',tags,'tests',tests,'projections',labels,'cells',cells,'distinct coefficients',len(events))
    print('PASS')


if __name__=="__main__":
    run()
