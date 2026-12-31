"""Three exclusions for the digit of 270 after pair100W."""
from pathlib import Path
from functools import cache
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from grouped40V import check as m
Q,t,core,cut,six=m.Q,m.t,m.core,m.cut,m.six

def code_for(tag):
    return (*m.prev.code_for("101")[:-1],tag,"101")

def allowed(n,r,code,u,c):
    if n==198 and code[-2][5]!='9':return (r%6==4)==(code[-2][5]!='X')
    if n==396 and code[-2][6]!='9':
        h=code[-2][6]
        if h=='X':return r%6!=4
        return r%12==4+6*int(h)
    if n==420:
        if code[-2][3:5]=="99":return r%12 in (0,4,10)
        return r%12=={'11':10,'10':4,'00':0}[code[-2][3:5]]
    if n==280:return r%2==0
    if n==378 and code[-2][2]!="9":return (r%6==4)==(code[-2][2]!='X')
    if n==330:return r%6==4
    if n==250:return r%2==0
    if n==270:return r%6==0
    return m.allowed(n,r,(*code[:-2],code[-2][:2],code[-1]),u,c)

def position(z,t,j,k,params):
    q,path,jj,zone,half,ter,h,r=params[-2]
    params=(q+path,params[-1])
    a,b,c,_=m.position(z,t,j,k,params)
    a+=8
    if z==1:
        c+=int(ter==str(j%3))+int(h==str(t%2) and r==str(j%3))
    b+=int(z==1 and jj in "01" and j==int(jj))
    s=0
    k=int(t%2)
    if z==0:
        if t%4==1:
            a-=40
            k=0
        if not j:
            a+=200
            if path=="F":s=40*int(t%4!=1)
            if path=="6":s=200*int(t%2==0)
            if path=="G":
                s=40*int(t%4==3)
                k=4
    return a-s,b,c,k,s,z,int(int(zone)==z and t%2==int(half))

@cache
def cell(z,caps,a,b,c,k,s,mark,p):
    d,e,f=caps
    assert 7*(1000-e)>=2000 and a<=888 and b<=4 and c<=5 and mark==z
    v,r,w=(Q(1000,p*(1000-cap)) for p,cap in zip((5,7,11),caps))
    M=min(Q(1),Q(1000-a,1000-d))
    U=max(M,v)
    V=min(Q(1),r*(7-b))
    W=min(Q(1),w*(11-c))
    assert 0<max(v,r,w)<1 and c+mark<=10 and b+1+z<=6
    Y=min(V,r*(6-b-z))
    first=Q(200-min(160,max(0,d-a)),1000-d)
    shrink=min(first-v/5,k*v/5)
    target=first-shrink
    m11=W-min(W,w*(11-c-mark))
    B=lambda h:max(Q(),Q(1000*(b+h)-7*e,7*(1000-e)))
    second=Q(200-min(160,max(0,d-a-160)),1000-d)
    p0=min(p,6-b-1-z)
    assert p0>=0
    J=target*(V-Y)+second*(B(p0)-B(0))
    A=first*(B(1+z+p)-B(p))+second*(B(p)-B(0))
    def high(i,j,k):
        X=1-v if i else U-v
        Y0=1-r if j else V-r
        Z=1-w if k else W-w
        val=X*Y0*Z
        if not i and not j:val-=J*Z
        if not i and not k:val-=v*m11*Y0
        if not i and not j and not k:val+=J*m11
        return max(Q(),val)/((1-v)*(1-r)*(1-w))
    pure=(U*V-J)*W-v*m11*V+J*m11
    assert 0<=pure<=1
    credit=(1-W)*(U*(1-V)+A)+W*shrink*(B(1+z+p)-B(p))+v*m11*(1-V)
    credit+=Q(max(0,a+s-d)-max(0,a-d),1000-d)
    return 1-U,tuple(high(*bits) for bits in six.bits3),pure,credit

def request(k,code,cut):
    _,z,l,u,*rest=k
    job,strip,delta=m.prev.x.request(k,code,cut)
    assert not strip and not delta
    y,h,j=code[-2][-3:]
    if z==1 and h in "01" and y!=j and l>=2 and u%2==int(h):return z,(99,),job
    if z==0:
        if l==1:return z,(1,2),job
        if l==2 and u==1:return z,(3,),job
        if l>=3 and u%4==1:
            assert job[2][-1]==150
            return z,(),job
    return z,(1,),job

@cache
def price(req):
    z,depths,job=req
    if z==1 and depths==(99,):
        shape,caps,order,bands=job
        assert bands[0]==bands[1]
        new=tuple(n for n in order if n!=396)+(396,)
        old=core.mixed[198]
        try:
            def trial(a):
                core.mixed[198]=(1,a,0,0,1)
                return m.accel.task((shape,caps,new,bands))
            L,R=trial(1),trial(2)
            return {n:0 if n==396 else (L[n]+R[n]+1)//2 for n in new}
        finally:core.mixed[198]=old
    if z!=0:return m.price((z,(1,),job))
    if not depths:return core.task(job)|{150:0}
    out=[]
    original=core.mixed[150]
    assert original==(1,1,2,0,0)
    try:
        for dep in depths:
            core.mixed[150]=(dep,*original[1:])
            out.append(core.task(job))
    finally:core.mixed[150]=original
    n=len(out)
    return {i:(sum(v[i] for v in out)+n-1)//n for i in core.mixed}

def install():
    m.install()
    six.positions=position
    six.cell=cell
    core.allowed=allowed
    core.request=request

def compare(tag,cert,bounds):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req={request(k,code,cut) for k,v in keys}
    jobs={r:price(r) for r in req}
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    credit=saving*10**15//sum(v for k,v in keys)
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    return count,val,credit,val+credit


def cases():
    for q in "013":
        yield q+"6999999","B"+q+"F0"
        for path in "FG":
            label=q+path
            yield label+"X99999","B"+q+"F0"
            for j in "01":
                head=label+j
                if q=="1":
                    yield head+"99999","C1G1"
                    continue
                for arm in ("00","10","11"):
                    key=head+arm
                    if q=="0" or arm=="11" or (arm=="10" and path=="F"):
                        yield key+"999","D"+q+"G"+arm
                        continue
                    base="E3G"+arm+"-"
                    yield key+"X99",base+"2988"
                    for y in ("01" if j=="0" else "012"):
                        if arm=="00":
                            yield key+y+"99",base+"1988"
                            continue
                        yield key+y+"X9",base+"1288"
                        for h in "01":
                            for e in ("01" if j==y=="0" else "012"):
                                suffix="2" if h=="1" and y!=e else "1"
                                yield key+y+h+e,base+"11"+h+suffix


sources=dict(cases())
tags=tuple(sources)
assert len(list(cases()))==len(tags)


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)==set(sources.values())
    return {k:data[v] for k,v in sources.items()}


if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base credit margin")
    for tag,cert in weights().items():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
