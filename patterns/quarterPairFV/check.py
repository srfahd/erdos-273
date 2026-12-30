"""Require simultaneous private points of 70 and 210 in each quarter of region 1."""
from ctypes import c_int,c_int64
from pathlib import Path
from functools import cache
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from moreLeftFV import check as left
from moreRightFV import check as right
from exteriorFV import check as p
from pairedFast import accel
from loss0100 import fast
Q,core,six=left.Q,left.core,left.six
assert core is right.core and six is right.six


def model(tag):
    assert tag in ("3N0","3NB","3NC")
    return left if tag=="3N0" else right


@cache
def single(q):
    w,(z,r,job)=q
    assert w==0 and z==1
    shape,caps,order,bands=job
    job=shape,caps,(70,)+tuple(i for i in order if i not in (70,210))+(210,),bands
    d=core.task(job)
    if r:
        e=p.ordinary(job,(70,),0)
        d={i:((20-r)*d[i]+r*e[i]+19)//20 for i in d}
    d[210]=0
    return d


@cache
def cell(z,caps,a,b,c,s,paired,odd,tag):
    assert z==1 and not s
    orig=model(tag).cell(z,caps,a,b,c,s,False,odd,tag)
    if paired:return orig
    d,e,f=caps
    U=Q(1000-max(a,d),1000-d)
    alpha,beta,eta=[1-Q(1000,p*(1000-cap)) for p,cap in zip((5,7,11),caps)]
    assert min(alpha,beta,eta)>0 and a<=648 and b+1<=6 and c+1<=10
    v=1-alpha
    V=Q(max(0,1000*b-7*e),7*(1000-e))
    C=Q(max(0,1000*c-11*f),11*(1000-f))
    D=Q(max(0,1000*(b+1)-7*e),7*(1000-e))-V
    F=Q(max(0,1000*(c+1)-11*f),11*(1000-f))-C if tag[-1]=='0' else 0
    T=v*Q(24-5*odd,25) if d<=208+40*odd else max(v/5,v-Q(max(0,d-a),1000-d))
    assert 0<T<=v<=U
    def high(i,j,k):
        Y,Z=(Q(1) if j else beta-V),(Q(1) if k else eta-C)
        X=U-v
        denom=(1 if j else beta)*(1 if k else eta)
        if i:return Y*Z/denom
        adj=X*Y*Z-T*D*Z*(1-j)-v*F*Y*(1-k)+T*D*F*(1-j)*(1-k)
        return max(Q(),adj)/(alpha*denom)
    pure=U*(1-V)*(1-C)-T*D*(1-C)-v*F*(1-V)+T*D*F
    assert 0<=pure<=1
    return 1-U,tuple(high(*bits) for bits in six.bits3),pure,orig[3]


@cache
def factors(z,l,u,caps,code,qq):
    m=model(code[-2])
    if z!=1 or (u-qq)%2**(min(l,3)-1):return m.factors(z,l,u,caps,code)
    original=m.t.envelope(z,l,u,caps,code)[0]
    before=six.cell,six.positions
    try:
        six.cell=cell
        def pos(z,t,j,k,params):
            a,b,c,s,omit,odd,tag=m.position(z,t,j,k,params)
            assert not omit
            return a,b,c,s,t%4!=qq,odd,tag
        six.positions=pos
        bands,W,pure,credit=six.one(z,l,u,caps,code[14:],0)
        assert not credit
        return original,W,pure
    finally:
        six.cell,six.positions=before


def request(k,code,cut,qq):
    m=model(code[-2])
    _,z,l,u=k[:4]
    mode=0
    if z==1:
        assert 2<=l<=4
        if not (u-qq)%2**(min(3,l)-1):mode=min(3,l)
    return mode,m.request(k,code,cut)


@cache
def partial(q):
    w,(z,r,job)=q
    assert w==0 and z==1
    shape,caps,order,bands=job
    order=(70,210)+tuple(m for m in order if m not in (70,210))
    job=shape,caps,order,bands
    labels=(c_int*(5*len(order)))(*(v for m in order for v in accel.mixed[m]))
    assert tuple(labels[:10])==(1,0,1,1,0,1,1,1,1,0)
    assert 7*(1000-caps[1])>=2000 and 0<=r<=6
    labels[5]=3
    scale,ev=accel.events(shape,bands)
    divided=[[],[]]
    for k in range(0,len(ev),4):
        assert ev[k]>=2
        divided[int(ev[k]>=3)].extend(ev[k:k+4])
    numerators=[0]*len(order)
    for kernel,data in zip((fast.price,accel._pair),divided):
        if not data:continue
        part=(c_int64*len(data))(*data)
        totals=(c_int64*(2*len(order)))()
        if kernel(*caps,labels,len(part)//4,part,totals):raise ArithmeticError
        raw=bytes(totals)
        for i in range(len(order)):
            v=int.from_bytes(raw[16*i:16*i+16],sys.byteorder,signed=True)
            assert v>=0
            numerators[i]+=v
    den=accel.area*scale*78125*117649*161051
    for d in caps:den*=1000-d
    assert numerators[1]==0
    d={m:(v*accel.S+den-1)//den for m,v in zip(order,numerators)}
    if r:
        aa,bb=core.mixed[70],core.mixed[210]
        core.mixed[70]=(1,0,2,1,0)
        core.mixed[210]=(3,1,2,1,0)
        try:e=core.task(job)
        finally:core.mixed[70],core.mixed[210]=aa,bb
        d={i:((20-r)*d[i]+r*e[i]+19)//20 for i in d}
    return d


def run(tag,cert,bounds,qq):
    m=model(tag)
    code=m.code_for(tag)
    core.request=lambda k,code,cut: request(k,code,cut,qq)
    core.factors=lambda z,l,u,caps,code: factors(z,l,u,caps,code,qq)
    tests=[(k,v) for k,v in cert if k[0]=="p"]
    jobs={}
    for k,v in tests:
        r=core.request(k,code,m.cut)
        a={0:m.price,2:partial,3:single}[r[0]](r[1])
        assert r not in jobs or jobs[r]==a
        jobs[r]=a
    count,base=core.check(code,m.cut,None,cert,bounds,jobs)
    credit=sum(v*m.t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in tests)*10**15//sum(v for k,v in tests)
    print(tag,qq,count,base,credit,base+credit,flush=True)
    assert count==len(tests) and base+credit>0


if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    core.tables(Path(sys.argv[1]))
    bounds=core.revised(*map(Path,sys.argv[1:3]))
    print("case quarter tests base credit margin")
    for m in (left,right):
        m.install()
        for tag,cert in m.weights().items():
            for qq in range(4):run(tag,cert,bounds,qq)
