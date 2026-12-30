"""Compare every changed physical coefficient by deducting scaled rectangle savings."""
from fractions import Fraction as Q
from itertools import product
from collections import Counter
import check as candidate

if not __debug__:
    raise RuntimeError("Enable assertions")


def verify(z,caps,a,b,c,n,s):
    p=candidate.pilot
    H,high,pure,C=p.cell(z,caps,a,b,c,n,s)
    observed=candidate.cell(z,caps,a,b,c,n,s)
    d,e,f=caps
    A,B=7000-7*e,11000-11*f
    if z!=1 or A==1000 or B==1000 or d==800:
        assert observed==(H,high,pure,C)
        return "unchanged"
    g=1+(A>=2000)
    def loss(i,j):return 1000*max(0,1000-max(0,7*e-1000*(b+i))-max(0,11*f-1000*(c+j)))
    def u(i):return max(0,1000*(b+i)-7*e)
    def v(i):return max(0,1000*(c+i)-11*f)
    D=u(g)-u(0)+(n-g)*(u(1)-u(0))
    F=v(1)-v(0)
    room=(A-u(0)-D)*(B-v(1))-loss(0,1)
    cross=min(room,D*F)
    E=min(room-cross,loss(g,0)-loss(0,0))
    assert E>=0 and cross>=0
    r=Q(200,1000-d)
    widths=[r-Q(min(160,max(0,d-a-160*i)),1000-d) for i in range(n-g+1)]
    gross=E*widths[0]+(loss(0,1)-loss(0,0))*r
    if D:
        wmean=((u(g)-u(0))*widths[0]+(u(1)-u(0))*sum(widths[1:]))/D
        gross+=cross*wmean
    corrected=list(high)
    for i,bits in enumerate(p.six.bits3):
        if bits==(0,0,0):
            rebate=(gross+loss(0,0)*(1-H-r))/((A-1000)*(B-1000)*(1-r))
        elif bits==(1,0,0):
            rebate=Q(loss(0,0),(A-1000)*(B-1000))
        else:continue
        corrected[i]=max(0,high[i]-rebate)
    newpure=max(0,pure-(gross+loss(0,0)*(1-H))/(A*B))
    assert observed==(H,tuple(corrected),newpure,C)
    if E<loss(g,0)-loss(0,0):return "reduced kE"
    if cross<D*F:return "reduced eta"
    return "full"


def main():
    p=candidate.pilot
    tables=p.base.certificates(candidate.here,candidate.tags)
    cells=set()
    count=0
    for tag in candidate.tags:
        args=p.code_for(tag)[7:]
        for key,w in tables[tag]:
            if key[0]!="p":continue
            _,z,l,u,d,e,f,order=key
            if z>=2:continue
            for t,j,k in product(range(u,16,2**(l-1)),range(9),range(3) if z else (9,)):
                count+=1
                cells.add((z,(d,e,f),*p.position(z,t,j,k,args)))
    print("cells",count,"distinct",len(cells))
    print(sorted(Counter(verify(*x) for x in cells).items()))


main()
results=Counter()
for e,f,b,c in product((0,100,143,163,200,248,286,306,400,500,714,857),(0,91,182,196,273,286,400,500,727,909),range(5),range(10)):
    for n in range(2,min(6-b,4)+1):
        d=(208,328,408,600,800)[(e+f+2*b+3*c+n)%5]
        results[verify(1,(d,e,f),208,b,c,n,0)]+=1
print(sorted(results.items()))
