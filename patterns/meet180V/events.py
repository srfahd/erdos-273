"""Cross-check placements, exchange of quarters and the 462 inequality."""
from pathlib import Path
import sys
if not __debug__:raise RuntimeError("Enable assertions")
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from itertools import product, permutations
from collections import Counter, defaultdict
from fractions import Fraction as Q
from meet180V import check

def transport():
    seen=set()
    cells=0
    data=defaultdict(set)
    for i,y,v,h,r,s in product(range(3),range(9),range(9),range(2),range(3),range(3)):
        perm=next(p for p in permutations(range(3)) if p[i]==0 and p[y%3]==int(i!=y%3))
        rho=[]
        for child in range(3):
            rho.append(next(p for p in permutations(range(3)) if
                 (child!=y%3 or p[y//3]==0) and
                 (child!=v%3 or p[v//3]==int(v!=y and child==y%3))))
        rows=[perm[m%3]+3*rho[m%3][m//3] for m in range(9)]
        assert set(rows)==set(range(9))
        fixed="A" if not h else ("B" if r==s else ("D" if i in (r,s) else "C"))
        possible="U"+fixed+("F" if h else "")+("E" if h and r!=s else "")
        for tag in check.tags:
            mask,q,p=tag.split('-')
            if p[1] not in possible:continue
            k=rows[y],rows[v],h,perm[r],perm[s]
            assert k in check.choices(p)
            if (tag,k) in seen:continue
            seen.add((tag,k))
            for t,m in product(range(8),range(9)):
                count5=208+40*(t%2)+200*(t%4==1)+200*(m==y)
                count7=min(4,1+(m%3==i)+(m==v)+(t%2==0)+(t==int(p[0])))
                count11=2+(t%4==int(q))+(m%3==r)+(t%2==h and m%3==s)
                marks=min(6-count7,2+(t%4==int(p[4]))+(p[2]=='1' and t%2==int(p[3])))
                expected=(count5,count7,count11,marks,0)
                assert check.position(1,t,rows[m],k,check.code_for(tag)[7:])==expected
                data[tag,t].add(expected)
                cells+=1
    assert len(seen)==sum(len(check.choices(t.split('-')[2])) for t in check.tags)
    print("representatives",len(seen),"region 1 cells",cells)
    for tag in check.tags:
        mask,q,p=tag.split('-')
        for t,m in product(range(8),range(9)):
            count5=408+40*(str(t%4) in mask)+240*(t%2)+200*(t%4==1)+200*(t%2==0 and m%3==0)
            count7=int(t%2==0)+(t==int(p[0]))
            count11=1+(t%4==int(q))
            marks=int(t%2==0 or str(t%4) not in mask)+(t%4==int(p[4]))+(p[2]=='0' and t%2==int(p[3]))
            expected=(count5,count7,count11,marks,0)
            assert check.position(0,t,m,9,check.code_for(tag)[7:])==expected
            assert marks+count7<=6 and (count5<=800 or marks<=1 and count7==0)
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
def verify_cases():
    left=Counter()
    for missing,q,e,b,addr,h,i,r,s in product((0,2,3),range(4),range(0,8,2),(0,2),("00","10","11"),(0,1),range(3),range(3),range(3)):
        fixed="A" if not h else ("B" if r==s else ("D" if i in (r,s) else "C"))
        possible="U"+fixed+("F" if h else "")+("E" if h and r!=s else "")
        def match(tag):
            mask,Q,p=tag.split('-')
            if p[1] not in possible or p[2:4] not in ('92',addr):return False
            for swap in (0,2):
                flip=lambda t:t^swap if not t%2 else t
                if int(Q)!=flip(q) or str(flip(missing)) in mask:continue
                if p[0]!='8' and int(p[0])!=flip(e%4):continue
                if p[4]!='9' and int(p[4])!=flip(b):continue
                return True
            return False
        if not any(map(match,check.tags)):
            left[missing,q,addr,fixed]+=1
    print("remaining",sorted(left.items()))
    if len(check.tags)>25:assert all(q==3 and addr=="00" and f in ("C","D") for m,q,addr,f in left)
if __name__=="__main__":
    verify_cases()
    profiles(transport())
    print("PASS")
