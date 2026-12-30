"""Recompute the region 1 supports and test the 462 inequality on every event."""
from pathlib import Path
import sys
if not __debug__:raise RuntimeError("Enable assertions")
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from cross180V import check
from fractions import Fraction as Q
from itertools import product, permutations

def transport():
    seen=set()
    cells=0
    for i,h,v,r in product(range(3),range(3),range(9),range(3)):
        perm=next(p for p in permutations(range(3)) if p[i]==0 and p[h]==int(i!=h))
        rows=[perm[m%3]+3*((m//3-v//3)%3) for m in range(9)]
        assert set(rows)==set(range(9))
        for tag in check.tags:
            mask,q,p=tag.split('-')
            active=int(p[1])
            k=(perm[h],rows[v],perm[r] if active else 9)
            assert k in check.choices(p)
            if (tag,k) in seen:continue
            seen.add((tag,k))
            for t,m in product(range(8),range(9)):
                count5=208+40*(t%2)+200*(t%4==1)+200*(t%2==active and m%3==h)
                count7=1+(m%3==i)+(m==v)+(t%2==0)
                count11=2+(t%4==int(q))+(active and m%3==r)
                assert check.position(1,t,rows[m],k,check.code_for(tag)[7:])==(count5,count7,count11,2,0)
                cells+=1
    print("representatives",len(seen),"region 1 cells",cells)


def profiles():
    check.install()
    certs=check.certificates()
    values=set()
    for tag in check.tags:
        code=check.code_for(tag)
        for key,w in certs[tag]:
            if key[:2]!=['p',1]:continue
            _,_,l,u,d,e,f,order=key
            for t,j,k in product(range(u,8,2**(l-1)),range(9),check.choices(code[11])):
                a,b,c,n,s=check.position(1,t,j,k,code[7:])
                assert s==0 and n==2 and a<=648 and b<=4 and c<=4
                values.add((d,e,f,a,b,c))
    cnt=0
    for d,e,f,a,b,c in values:
        r=Q(200,1000-d)
        v=Q(1000,7*(1000-e))
        w=Q(1000,11*(1000-f))
        if max(r,v,w)==1:continue
        g=2 if 2*v<=1 else 1
        X=lambda i: Q(1000*(b+i)-7*e,7*(1000-e))
        Y=lambda i: Q(1000*(c+i)-11*f,11*(1000-f))
        K=lambda i,j: max(0,v*w+min(0,X(i))*w+min(0,Y(j))*v)
        U,V=max(X(0),0),max(Y(0),0)
        E=[max(0,X(g))-U]+[max(0,X(1))-U]*(2-g)
        D,F=sum(E),max(0,Y(1))-V
        R=(1-U-D)*(1-V-F)-K(0,1)
        eta=min(1,R/(D*F)) if D*F else 1
        extra=min(K(g,0)-K(0,0),R-eta*D*F)
        assert 0<=extra<=K(g,0)-K(0,0) and 0<=eta<=1
        for L in product(range(2),repeat=len(E)+1):
            P=sum(x*h for x,h in zip(L,E))
            i,j=g*L[0]+sum(L[1:-1]),L[-1]
            cap=(1-U-P)*(1-V-F*j)-K(0,j)-extra*L[0]-eta*P*F*j
            optimum=max(s*Y(j)+t*X(i)+min(s,v)*min(t,w)
                        for s,t in product((0,v,1),(0,w,1)))
            sharp=optimum-U*max(0,Y(j))-V*max(0,X(i))+U*V
            assert cap>=max(0,1-sharp)
            for x,y in ((1-U,1-V),(1-U-v,1-V-w)):
                coeff=(x-P)*(y-F*j)-K(0,j)-extra*L[0]-eta*P*F*j
                upper=x*y-K(0,0)-extra*L[0]-(K(0,1)-K(0,0)+x*F)*j-P*(y-(1-eta)*F)
                assert coeff<=upper,(coeff,upper,P,F,j,eta,K(0,0),K(0,j),K(0,1),x,y)
            cnt+=1
    print("profiles",len(values),"actual mark patterns",cnt)

if __name__=="__main__":
    transport()
    profiles()
    print("PASS")
