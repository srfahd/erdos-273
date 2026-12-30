from pathlib import Path
import sys
if not __debug__:raise RuntimeError("Enable assertions")
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
"""Cross-check quarter 2 including physical row transport and the pair cap."""
from itertools import product, permutations
from collections import Counter, defaultdict
from fractions import Fraction as Q
from quarter2V import check

def transport():
    seen=set()
    cells=0
    data=defaultdict(set)
    for i,v,r,s,h,e in product(range(3),range(9),range(3),range(3),range(2),(0,2,4,6)):
        order=list(dict.fromkeys([i,v%3,r,s,0,1,2]))
        assert sorted(order)==[0,1,2]
        rows=[order.index(m%3)+3*((m//3-v//3)%3) for m in range(9)]
        assert set(rows)==set(range(9))
        relation="B" if r==s else ("D" if i in (r,s) else "C")
        code0=("80C" if relation=="C" else "80H") if not h else ("81B" if r==s else str(e%4)+"1"+relation)
        for prefix in ("D0","D1","F0","F1"):
            tag="013-2-"+prefix+code0
            assert tag in check.tags
            k=rows[v],order.index(r),order.index(s)
            assert k in check.choices(prefix+code0)
            if (tag,k) in seen:continue
            seen.add((tag,k))
            for t,m in product(range(8),range(9)):
                t0=t^4 if t%4==e%4 and e>=4 else t
                count5=208+40*(t%2)+200*(t%4==1)
                count7=min(4,1+(m%3==i)+(m==v)+(t%2==0)+(t==e and code0[0]!="8"))
                count11=2+(t%4==2)+(m%3==r)+(t%2==h and m%3==s)
                expected=(count5,count7,count11,2,0)
                assert check.position(1,t0,rows[m],k,check.code_for(tag)[7:])==expected
                data[tag,t0].add(expected)
                cells+=1
    assert len(seen)==sum(len(check.choices(t.split('-')[2])) for t in check.tags)
    print("representatives",len(seen),"region 1 cells",cells)
    cases=set()
    zones=Counter()
    for y,h in product(range(9),range(3)):
        perm=next(p for p in permutations(range(3)) if p[y%3]==0 and p[h]==int(y%3!=h))
        rows=[perm[m%3]+3*((m//3-y//3)%3) for m in range(9)]
        for tag in check.tags:
            mask,q,p=tag.split('-')
            if int(p[1])!=(h!=y%3):continue
            for t,m in product(range(8),range(9)):
                q=t%4
                active=m==y
                regular=int(q!=2)
                marked=int(not t%2)
                X=t%2==0 and m%3==h
                count5=408+40*regular+240*(t%2)+200*(q==1)+200*X+200*active
                count7=int(t%2==0)+(t==int(p[2]))
                count11=1+(q==2)
                drop=0
                if active and p[0]=="D" and q==1:drop=200
                if active and p[0]=="F" and q!=1:drop=40*((t%2)+regular)
                expected=(count5-drop,count7,count11,marked,drop)
                assert check.position(0,t,rows[m],9,check.code_for(tag)[7:])==expected
                if count5-drop>800:cases.add(expected)
                zones[X]+=1
    print("region 0 cells",sum(zones.values()),"with 180",zones[True],"above 800",sorted(cases))
    return data

def profiles(data):
    check.install()
    certs=check.certificates()
    values=set()
    for tag in check.tags:
        code=check.code_for(tag)
        for key,w in certs[tag]:
            if key[:2]!=['p',1]:continue
            _,_,l,u,d,e,f,order=key
            for t in range(u,8,2**(l-1)):
                for a,b,c,n,s in data[tag,t]:
                    assert s==0 and 2<=n<=4 and a<=648 and b<=4 and c<=5
                    values.add((d,e,f,a,b,c,n))
    cnt=0
    for d,e,f,a,b,c,n in values:
        r=Q(200,1000-d)
        v=Q(1000,7*(1000-e))
        w=Q(1000,11*(1000-f))
        if max(r,v,w)==1:continue
        g=2 if 2*v<=1 else 1
        X=lambda i: Q(1000*(b+i)-7*e,7*(1000-e))
        Y=lambda i: Q(1000*(c+i)-11*f,11*(1000-f))
        K=lambda i,j: max(0,v*w+min(0,X(i))*w+min(0,Y(j))*v)
        U,V=max(X(0),0),max(Y(0),0)
        E=[max(0,X(g))-U]+[max(0,X(1))-U]*(n-g)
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
    profiles(transport())
    print("PASS")
