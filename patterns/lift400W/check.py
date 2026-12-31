"""Shorten the union by two different lifts in the eighth of 400."""
from functools import cache
from pathlib import Path
import gzip
import json
import sys
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from avoid270W import check as base
from quarter240W import check as previous

first=base.first
Q,t,prev,core,cut=first.Q,first.t,first.prev,first.core,first.cut



tags=("o03","o23","o43")+tuple(
    "i"+i+e+f for i in "24" for e in "37"
    for f in (("0","2","4","6","8","1J","1G") if i=="2" else ("0","2","4","8","1J","1G"))
)


def code_for(tag):
    code=first.code_for("L30"+tag[1])
    return (*code[:-2],tag,*code[-2:])


def allowed(m,r,code,u,c):
    tag=code[-3]
    if m==400 and len(tag)>3 and tag[3]!="9":
        return r%16==2*int(tag[3]) if tag[3]!="8" else r%2==1
    if m==240:return r%6==0 and r%16==2*int(tag[2])
    return base.allowed(m,r,code,u,c)


def position(z,t,j,k,params):
    tag=params[-3]
    a,b,c=first.position(z,t,j,k,params)
    has400=len(tag)>3 and t%8==int(tag[3])
    a+=40*int(has400)
    c+=int(tag[0]=="i" and t==3)
    a+=200*int(not z and t%8==int(tag[2]))
    r=int(not z)+t%2
    if has400 and z and tag.endswith("G"):r+=1
    s=40*int(has400 and not z and not j and tag.endswith("J"))
    return a-s,b,c,s,r


@cache
def rcell(z,caps,a,b,c,s,fractional):
    assert z==1 and fractional in (0,1,2)
    assert not s
    assert z==1 and a<=800 and b<=5 and c<=9
    d,e,f=caps
    r,v,w=(Q(1000,p*(1000-cap)) for p,cap in zip((5,7,11),caps))
    H=Q(max(0,a-d),1000-d)
    U=1-H
    T=min(U,((10-fractional)*r/5))
    def B(i):
        return max(0,b+i-Q(7*e,1000))*v
    def C(i):
        return max(0,c+i-Q(11*f,1000))*w
    def k(i,j):
        return v*w*max(0,1-max(0,Q(7*e,1000)-b-i)-max(0,Q(11*f,1000)-c-j))
    V,W=B(0),C(0)
    D,F=B(1)-V,C(1)-W
    assert 0<=D<=1-v-V and 0<=F<=1-w-W and r<=T<=U
    k0=k(0,0)
    kL=k(0,1)-k0
    kE=k(1,0)-k0
    budget=(1-V-D)*(1-W-F)
    assert 0<=k0<=k0+kL<=k0+kL+kE<=v*w<=budget
    slack=budget-k0-kL
    cross=min(D*F,slack)
    kE=min(kE,slack-cross)
    assert k0+kL+kE+cross<=budget
    def joint(X,Y,Z):
        return max(Q(),(Y*Z-k0)*X-(Z*D+kE)*T-(Y*F+kL-D*F+cross)*r)
    def high(i,j,l):
        normal=1-r,1-v,1-w
        widths=tuple(p-(0 if bit else loss) for p,bit,loss in zip(normal,(i,j,l),(H,V,W)))
        X,Y,Z=widths
        if not all(normal):return core.prod(x/y if y else 1 for x,y in zip(widths,normal))
        if not j and not l:
            if i:return max(Q(),Y*Z-k0)/((1-v)*(1-w))
            return joint(X,Y,Z)/core.prod(normal)
        mass=X*Y*Z
        if not i and not j:mass-=T*D*Z
        if not i and not l:mass-=r*F*Y
        return max(Q(),mass)/core.prod(normal)
    coeff=tuple(high(*bits) for bits in t.prev.bits3)
    pure=joint(U,1-V,1-W)
    credit=Q()
    assert 0<=pure<=1 and all(0<=x<=1 for x in coeff)
    return H,coeff,pure,credit


@cache
def strips(l,u,caps,code):
    v=Q(200,1000-caps[0])
    pairs=[]
    for q in range(u,8,2**(l-1)):
        entry=position(1,q,0,0,code)
        U=1-cell(1,caps,*entry)[0]
        T=min(U,(10-entry[-1])*v/5)
        assert v<=T<=U
        pairs.append((1-T,U-T))
    def matrix(k):
        ordered=sorted((x[k] for x in pairs),reverse=bool(k))
        row=tuple(core.band(ordered,a) for a in range(1,5))
        return prev.prev.correct((row,row),l)
    return matrix(0),matrix(1)


def request(key,code,cut):
    _,z,l,u=key[:4]
    r=0 if z else 1+int(l>=2 and u%2)
    return r,prev.request(key,code,cut)


price=previous.price

def install():
    base.install()
    if "--fast" in sys.argv:
        from spot240.four import accelerate
        core.task=accelerate
    from place240W.check import fast_union
    first.x.fast_union=fast_union
    t.prev.positions=position
    t.prev.cell=cell
    prev.strips=strips
    core.allowed=allowed
    core.request=request



from math import gcd
labels=420,630,990,1050,2970
assert all(2**a*3**b*5**h*7**i*11**j==n and (h,i,j) in ((1,1,0),(2,1,0),(1,0,1))
           for n in labels for a,b,h,i,j in [core.mixed[n]])


@cache
def rates(z,caps,a,b,c,r):
    d,e,f=caps
    assert a<=928 and (not z or a<=800) and b<=5 and c<=4
    v=Q(200,1000-d)
    U=min(Q(1),Q(1000-min(a,800),1000-d))
    T=min(U,(10-r)*v/5) if z else (5-r)*v/5
    W=Q(200-min(160,max(0,d-a)),1000-d)
    assert 0<v/5<=W<=v<=U
    assert (z and v<=T<=U) or (not z and W==v)
    B=lambda p:Q(max(0,(b+p)*1000-7*e),7*(1000-e))
    C=lambda p:Q(max(0,(c+p)*1000-11*f),11*(1000-f))
    initial=C(0)*(B(0)*U+T*(B(1)-B(0)))+z*B(0)*v*(C(1)-C(0))
    def extra(m):
        h,i,j=core.mixed[m][2:]
        if i:
            w=W if h==1 else v/5
            width=min(w,T)
            return C(0)*(width*(B(2)-B(1))+(w-width)*(B(1)-B(0)))
        return B(0)*v*(C(z+1)-C(z))
    return initial,tuple(extra(m) for m in labels)


@cache
def cell(z,caps,a,b,c,s,width):
    H,high,pure,credit=(rcell if z else previous.cell)(z,caps,min(a,888),b,c,s,width)
    return H,high,pure,credit+rates(z,caps,a,b,c,width)[0]


def charges(keys,code):
    result={n:[Q() for i in range(gcd(n,864))] for n in labels}
    for x in range(0,864,2):
        z=x%3
        if z==2:continue
        a,b,c,s,r=position(z,x//2%16,x%27//3,0,code[14:])
        for (_,reg,l,u,d,e,f,order),v in keys:
            if z!=reg or x%(1<<l)!=2*u:continue
            for n,p in zip(labels,rates(z,(d,e,f),a,b,c,r)[1]):
                result[n][x%len(result[n])]+=v*p/864
    return result


def compare(tag,cert,bounds):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    jobs={r:price(r) for r in {request(k,code,cut) for k,v in keys}}
    total=sum(v for k,v in keys)
    fees=charges(keys,code)
    gains=[]
    def report(prices,w,g):
        assert w==total
        for n in labels:
            a,b=core.mixed[n][:2]
            d=gcd(n,144)
            assert gcd(n,864)==2**a*3**b and len(fees[n])%d==0
            P={y:Q(prices[n][y],core.S) for y in range(d) if allowed(n,y,code,None,cut)}
            old=max(P.values())
            new=max([Q()]+[p-min(fees[n][y::d]) for y,p in P.items()])
            assert old>=new
            gains.append((old-new)*10**15//w)
    count,val=core.check(code,cut,None,cert,bounds,jobs,report=report)
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    credit=saving*10**15//total
    assert count==len(keys) and len(gains)==len(labels)
    return count,val,credit,*gains,val+credit+sum(gains)



def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert len(data)==len(sources)
    return {tag:data[sources.index(source(tag))] for tag in tags}



def source(tag):
    if tag.startswith("o"):return tag
    return tag[1]+("1" if tag[3]=="8" else tag[3])


sources=sorted(set(map(source,tags)))


if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base credit",*labels,"margin")
    for tag,cert in weights().items():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
