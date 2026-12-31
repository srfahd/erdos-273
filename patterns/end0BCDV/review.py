"""Price direct strips at both union boundaries and integrate clipped tests."""
from collections import Counter
from math import lcm
from pathlib import Path
import sys
if not __debug__:raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from pairedFast import accel
from small280V import review as clipped


def direct(l,req):
    # The binary strip is a full interval of length 2**(-l).
    # Insert the endpoints 2/9, 4/27 and 1/9 separately, with the original
    # binary discounts. No averaging of different prices or orders.
    flag,(width,fixed,(z,depths,job))=req
    shape,caps,order,(lo,hi)=job
    assert flag and z==1 and not width and not fixed and depths==(1,)
    assert 1<=l<=8 and shape==((2**(8-l),)*81,5)
    assert 7*(1000-caps[1])>=2000
    assert len(order)==len(accel.mixed)==517 and set(order)==set(accel.mixed)
    assert accel.mixed[198]==(1,2,0,0,1) and accel.mixed[396]==(2,2,0,0,1)
    A,J=accel.A,accel.J
    xx=[2**(A-a) for a in range(l,A+1)]+[0]
    yy=[3**(J-1),2*3**(J-2),4*3**(J-3)]+[3**(J-b) for b in range(2,J+1)]+[0]
    strips=[]
    for a,(x,x0) in enumerate(zip(xx,xx[1:]),l):
        for b,(y,y0) in enumerate(zip(yy,yy[1:]),1):
            n=(x-x0)*(y-y0)
            slot=min(a,4)-1
            base=lo[slot]
            peak=base+6*(hi[slot]-base)
            assert 0<=base<=peak<=1
            # The final ninth is the interval (8/27, 9/27] in global units.
            final=(x-x0)*max(0,y-max(y0,8*3**(J-3)))
            assert not final or b==1
            strips.append((a,b,n,(n-final)*base+final*peak))
    assert sum(n for a,b,n,v in strips)==xx[0]*yy[0]
    assert sum(n for a,b,n,v in strips if b>=2)*3==2*xx[0]*yy[0]
    assert sum(n for a,b,n,v in strips if b>=3)*9==4*xx[0]*yy[0]
    scale=lcm(*(v.denominator for a,b,n,v in strips))
    assert 1<=scale<=2000
    values=[]
    for a,b,n,v in strips:
        assert 0<=v<=n and (scale*v).denominator==1
        values.extend((a,b,n*scale,int(v*scale)))
    # Ranks 2 and 3 are the two additional strips. The original ranks
    # 2,...,J are now 4,...,J+2. Disable the absorbed labels in place.
    def row(m):
        a,b,i,j,k=accel.mixed[m]
        if b>=2:b+=2
        if flag&1:
            if m==396:a=A+1
            if m==198:b=2
        if flag&2:
            if m==378:a=A+1
            if m==126:b=3
        return a,b,i,j,k
    order=(70,210)+tuple(m for m in order if m not in (70,210))
    labels=(accel.c_int*(5*len(order)))(*(v for m in order for v in row(m)))
    result=(accel.c_int64*(2*len(order)))()
    events=(accel.c_int64*len(values))(*values)
    assert not accel._pair(*caps,labels,len(strips),events,result)
    raw=bytes(result)
    unit=2**A*3**J*scale*5**7*7**6*11**5
    for d in caps:unit*=1000-d
    got=check.price(req)
    assert set(got)==set(order) and got[210]==0
    if flag&1:assert got[396]==0
    if flag&2:assert got[378]==0
    diffs=Counter()
    for i,m in enumerate(order):
        val=int.from_bytes(raw[i*16:(i+1)*16],sys.byteorder,signed=True)
        assert val>=0
        actual=(val*10**16+unit-1)//unit
        assert got[m] in (actual,actual+1),(m,got[m],actual)
        diffs[got[m]-actual]+=1
    return diffs


class Clip:
    core=check.core
    @staticmethod
    def price(original):
        return check.price((False,original))


def combines(tag,z,l,u):
    if z!=1:return False
    y,ninth,w,h=map(int,tag[4:])
    if y==w:
        together=False
    else:together=all((x-2*h)%4==0 for x in range(2*u,256,2**l))
    rows=range(1,243,3)
    first={r for r in rows if (r-1-3*y)%9==0}
    second={r for r in rows if (r-1-3*w)%9==0}
    assert len(first)==len(second)==27 and len(first|second)==(27 if y==w else 54)
    base={r for r in rows if (r-1)%9==0}
    extra={r for r in rows if (r-1-3*ninth)%27==0}
    assert len(base|extra) in (27,36)
    return int(together)+2*int(len(base|extra)==36)


def run():
    assert sys.argv[3:]==["--signed"]
    check.core.tables(Path(sys.argv[1]))
    check.install()
    clipped.m=Clip
    union,clips=Counter(),Counter()
    merged,seen=set(),set()
    variable=Counter()
    tests=nm=nc=0
    groups=Counter()
    for tag,cert in check.weights():
        code=check.code_for(tag)
        for key,v in cert:
            if key[0]!='p':continue
            _,z,l,u,d,e,f,order=key
            tests+=1
            req=check.request(key,code,check.cut)
            flag,original=req
            width,fixed,(region,depths,job)=original
            assert flag==combines(tag,z,l,u) and z==region
            if flag:
                nm+=1
                assert job[2]==tuple(order) and job[1]==(d,e,f)
                if req not in merged:
                    union.update(direct(l,req))
                    groups[flag]+=1
                    if job[3][0]!=job[3][1]:variable[flag]+=1
                    merged.add(req)
            if not z and l>=3 and u%4==1:
                assert width==88 and fixed==(10,30,40,60,100,150,250)
                nc+=1
                index=(l,u,d,e,f,tuple(order),original)
                if index not in seen:
                    clips.update(clipped.integrate(key,original))
                    seen.add(index)
            else:assert not width and not fixed
    print("tests",tests,"unique union types",sorted(groups.items()),"variable",sorted(variable.items()))
    for name,n,k,r in (("combined",nm,len(merged),union),("clipped",nc,len(seen),clips)):
        assert sum(r.values())==517*k
        print(name,n,"distinct",k,"prices",sum(r.values()),"rounded excess",sorted(r.items()))
    print("PASS")


if __name__=="__main__":run()
