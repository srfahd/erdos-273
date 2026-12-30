import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from half240V import check
from fractions import Fraction as Q
from itertools import product
from collections import Counter

if not __debug__:raise RuntimeError('Assertions required')
def main():
    tags=set()
    seen=set()
    missing=set()
    points=Counter()
    for gap,e,x,h,y,i,d in product((0,2,3),range(0,8,2),range(1,8,2),range(3),range(9),range(2),'DF'):
        mask='012' if gap==3 else '013'
        T=lambda t:t^2 if gap==0 and t%2==0 else t
        e0=T(e)%4
        X=lambda t:T(t)^(4 if (t%4==x%4 and x>=4) or (t%4==e%4 and e>=4) else 0)
        assert X(x)==x%4 and X(e)==e0
        assert set(map(X,range(8)))==set(range(8))
        assert all((X(t)%4==3)==(t%4==3) and ((str(X(t)%4) in mask)==(t%4!=gap)) for t in range(8))
        mult=1 if (h-y)%3<2 else -1
        J=lambda j:mult*(j-y)%9
        assert J(y)==0 and J(h)%3==int(h!=y%3)
        suffixes=('88A',) if x%4==1 else ('80C','80H') if i==0 else (('81B' if d=='D' else str(e0)+'1B'),str(e0)+'1C',str(e0)+'1D')
        for s in suffixes:
            tag=f"{mask}-3-{d}{J(h)%3}{s}"
            assert tag in check.tags
            tags.add(tag)
            if tag in seen:continue
            seen.add(tag)
            code=check.code_for(tag)
            for t,j in product(range(8),range(9)):
                rows=2+(t%4==1)+(t%2)+(j%3==h and t%2==0)+(t==x)+(y==j)
                lifts=t%2+(t%4!=gap)
                if y==j and d=='D' and t%4==1:
                    rows-=1
                    s5=200
                elif y==j and d=='F' and t%4!=1:
                    s5=40*lifts
                    lifts=0
                else:s5=0
                a,b,c,n,u=check.position(0,X(t),J(j),9,code[7:])
                assert a==200*rows+40*lifts+8 and u==s5
                assert (a>=1000)==(rows>=5)
                assert b==(t%2==0)+(s[0]!='8' and t==e)
                assert c==1+(t%4==3)
                assert n==(t%2==0 or t%4==gap)
                if t%4==gap and x==t:missing.add((a,u,n))
                points[a,b,c,n,u]+=1
    assert tags==set(check.tags)
    assert missing=={(848,0,1),(1048,0,1),(1008,40,1)}
    caps={tuple(key[4:7]) for cert in check.certificates().values() for key,w in cert if key[:2]==['p',0]}
    checks=0
    for (a,b,c,n,u),cap in product(points,caps):
        if a<=800:continue
        d,e,f=cap
        H,F,P,C=check.cell(0,cap,a,b,c,n,u)
        if b==0:
            assert C==Q(max(a-1000,0)+u,1000-d)
            if a>=1000:assert P==0 and not any(F)
            else:
                y=1-Q(max(0,1000*n-7*e),7*(1000-e))
                z=1-Q(max(0,1000*c-11*f),11*(1000-f))
                assert P==Q(1000-a,1000-d)*y*z
        else:
            assert n==1 and a<1000
            assert (H,F,P,C-Q(u,1000-d))==check.raw(0,cap,a,b,c,n)
        checks+=1
    print("tags",len(tags),"cells",sum(points.values()),"tests over 800",checks)
    print("missing quarter with 240",sorted(missing))
    print("PASS")
if __name__=="__main__":main()
