"""Transport raw 240, 180 and 270 addresses and check the two pure rules."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from right240V import check
from fractions import Fraction as Q
from itertools import permutations,product
from collections import Counter

if not __debug__:raise RuntimeError('Assertions required')
def transport():
    tags=set()
    cells=set()
    sequences=0
    for missing,q,e,h,y,d in product((0,2,3),range(4),range(8),range(3),range(9),"DF"):
        swap=missing==0 or (missing==3 and q==2)
        def T(t):
            t=t^2 if swap and t%2==0 else t
            return t^4 if t%4==E%4 and E>=4 else t
        E=e^2 if swap and e%2==0 else e
        assert T(e)<4 and set(map(T,range(8)))==set(range(8))
        for t in range(8):
            assert (t%4==1)==(T(t)%4==1)
            assert t%2==T(t)%2
        perm=next(p for p in permutations(range(3)) if p[y%3]==0 and p[h]==int(y%3!=h))
        J=lambda j:perm[j%3]+3*((j//3-y//3)%3)
        assert set(map(J,range(9)))==set(range(9)) and J(y)==0
        A="".join(map(str,sorted(T(i)%4 for i in range(4) if i!=missing)))
        tag=f"{A}-{T(q)%4}-{d}{perm[h]}{T(e)}"
        assert tag in check.tags
        code=check.code_for(tag)
        assert {k for k in range(48) if check.allowed(tag,240,k,code,None,None)}=={k for k in range(4,48,6) if k%16==2*T(e)}
        seq=tuple((T(t),t%4==q,t%4==missing,t==e) for t in range(8))
        sequences+=1
        if tag in tags:continue
        tags.add(tag)
        params=code[7:]
        for t,j in product(range(8),range(9)):
            a=408+240*(t%2)+200*(t%4==1)+40*(t%4!=missing)+200*(j==y)+200*(t%2==0 and j%3==h)
            s=0
            if j==y:
                if d=="D" and t%4==1:s=200
                if d=="F" and t%4!=1:s=40*((t%4!=missing)+(t%4==3))
            p=check.position(0,T(t),J(j),9,params)
            assert p==(a-s,int(t%2==0),1+(t%4==q),int(t%2==0 or t%4==missing),s)
            if p[0]>800 and p[1]:cells.add(p)
        for t,j,v,r in product(range(8),range(9),range(3),range(3)):
            a=208+40*(t%2)+200*(t%4==1)+200*(t==e)
            p=check.position(1,T(t),j,(v,r),params)
            assert p==(a,1+(t%2==0)+(j%3==0)+(j==v),2+(t%4==q)+(j%3==r),2,0)
    assert tags==set(check.tags)
    print("original addresses",sequences,"tags",len(tags),"physical cells",len(tags)*720)
    caps={tuple(key[4:7]) for cert in check.certificates().values() for key,w in cert if key[:2]==['p',0]}
    for p,c in product(cells,caps):
        H,F,P,C=check.raw(0,c,*p[:4])
        d=c[0]
        assert d<=800<p[0]
        assert check.cell(0,c,*p)==(H,F,P,C+Q(p[4],1000-d))
    print("raw checks",len(caps)*len(cells),"PASS")
if __name__=="__main__":transport()
