"""Common comparison for 240 on a prescribed eighth of the progression of 30."""
from functools import cache
from pathlib import Path
import sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from tripleDV import check as prev
from all296DV.check import gains
core,t,cut,six,Q,m=prev.core,prev.t,prev.cut,prev.six,prev.Q,prev.m
raw=tuple(tag for tag in prev.cases if tag[0]=='3' and tag[1] in 'DF'
          and tag[4]==tag[6]!='0' and tag[5] in '03')
assert len(raw)==4


def code_for(tag):
    assert tag[:8] in raw
    p,i,r,f,e,d,w=tag[8:]
    assert p in '029' and i in '02469' and r in '39' and f in '012345679'
    assert w in '012' and d in 'UADFSKEGT'
    if d in 'DFSEGT':assert e in '0246'
    if d in 'EGT':assert tag[1]=='F'
    if d in 'AD':assert tag[1]=='D'
    if d=='K':assert e in '37'
    a=prev.code_for(tag[:8])
    return (*a[:18],tag[8:],*a[18:])


def position(z,t,j,k,params):
    a,b,c,s,omit,large=prev.position(z,t,j,k,(*params[:4],*params[5:]))
    if not z and not t%2 and not j%3 and a+8<=448:a+=200
    p,i,r,f,e,d,w=params[4]
    if z and t%8==int(i):b=min(5,b+1)
    if z and t%8==int(f):a+=40
    if r!='9' and t==int(r):c+=1
    extra=int(t%4==int(p))+int((z,t%2)==((0,0),(1,0),(1,1))[int(w)])
    if not z:
        if d=='A' and t%4==3 and not j:
            assert a==880 and not s
            a-=200
            s+=200
        if t%2==0 and j in (3,6):
            if d=='G':a,s=a-40,s+40
            if d=='T':omit=True
        if t%8==int(e):
            if d=='K':
                assert a+s==680+200*int(not j)
                a,s=a+s+200,0
            if d in 'DFSEGT':
                a+=200
                if d=='D' and not j:a,s=a-200,s+200
                if d=='F':a,s=a-40,s+40
                if d=='E' and j in (3,6):a,s=a-200,s+200
                if d=='S':omit=True
    return a,b,c,s,omit,large,extra


@cache
def cell(z,caps,a,b,c,s,omit,large,extra):
    if z:
        H,high,pure,saving=prev.pair.cell(z,caps,a,b,c,s,omit,large)
        if not extra:return H,high,pure,saving
        H2,high,pure,_=prev.pair.m.mark.cell(z,caps,a+8,b,c,0,False,0,(extra,None),shorten=False,rectangle=True)
        assert H==H2
        return H,high,pure,saving
    if omit and b==0:
        assert not extra
        return prev.pair.cell(z,caps,a,b,c,s,omit,large)
    assert large and 1<=b<=2 and 1<=c<=2
    d,e,f=caps
    x=min(800,a+8)
    N=extra+int(not omit)
    assert b+N<=6
    v,y,w=(Q(1000,q*(1000-cap)) for q,cap in zip((5,7,11),caps))
    assert 0<max(v,y,w)<1
    H=Q(max(0,x-d),1000-d)
    B=lambda n:Q(max(0,1000*n-7*e),7*(1000-e))
    V,C=B(b),Q(max(0,1000*c-11*f),11*(1000-f))
    J=(B(b+1)-V)*sum(Q(200-min(160,max(0,d-x-160*j)),1000-d) for j in range(N))
    def high(i,j,k):
        X=1 if i else 1-H/(1-v)
        Y=1 if j else 1-V/(1-y)
        Z=1 if k else 1-C/(1-w)
        if not i and not j:return Z*max(Q(),X*Y-J/((1-v)*(1-y)))
        return X*Y*Z
    pure=max(Q(),(1-H)*(1-V)-J)*(1-C)
    credit=Q(max(0,a+8+s-d)-max(0,a+8-d),1000-d)
    return H,tuple(high(*bits) for bits in six.bits3),pure,credit


def allowed(n,a,code,u,c):
    p,i,r,f,e,d,w=code[18]
    if n==462:return a%6==4
    if n==280:return a%4==0 and (p=='9' or a%8==2*int(p))
    if n==336:return a%12==4 and (i=='9' or a%16==2*int(i))
    if n==180:return a%12==0
    if n==400:return a%2==0 and (f=='9' or a%16==2*int(f))
    if n==240:return a%6==0 and (e=='9' or a%16==2*int(e))
    if n==352:return a%8==6 and (r=='9' or a%16==2*int(r))
    if n==420:return a%12==(0,4,10)[int(w)]
    return prev.allowed(n,a,(*code[:18],*code[19:]),u,c)


def eighth(z,l,u,code):
    return not z and l==4 and code[18][5]=='K' and u==int(code[18][4])


def request(key,code,cut):
    _,z,l,u=key[:4]
    flag,(width,fixed,job)=prev.request(key,code,cut)
    assert not flag
    e,d=code[18][4:6]
    if eighth(z,l,u,code):
        assert not width and not fixed and not job[1]
        width,fixed=88,(10,30,240,60,100,150,250,270)
    if not z and d=='S' and not u%2:
        assert not width
        region,depths,task=job
        if l in (1,2):depths=(2,3)
        elif l==3 and u==int(e)%4:depths=(4,)
        elif l==4 and u==int(e):
            depths=()
            shape,caps,order,bands=task
            task=shape,caps,tuple(n for n in order if n!=70)+(70,),bands
        job=region,depths,task
    if not z and d=='T' and not u%2:
        assert not width
        region,depths,task=job
        assert depths
        job=region,(0,),task
    return flag,(width,fixed,job)


@cache
def price(req):
    flag,(width,fixed,(z,depths,job))=req
    if depths!=(0,):return prev.price(req)
    assert not flag and not z and not width
    old=core.mixed[70]
    assert old==(1,0,1,1,0)
    try:
        core.mixed[70]=(2,1,1,1,0)
        full=core.task(job)
        core.mixed[70]=(2,2,1,1,0)
        short=core.task(job)
    finally:
        core.mixed[70]=old
    return {n:(2*full[n]+short[n]+2)//3 for n in full}


@cache
def factors(z,l,u,caps,code):
    if not eighth(z,l,u,code):return m.m.factors(z,l,u,caps,code)
    bands,high,pure,_=t.envelope(z,l,u,caps,code)
    d=caps[0]
    assert d<800
    weights={}
    for (bits,k,outer),v in high.items():
        i,j,h=bits
        if not i:assert v==0
        val=high[(1,j,h),k,outer]
        weights[bits,k,outer]=val if i else -val*Q(88,800-d)
    return bands,weights,pure


def omitted(tag):
    return (336,)*(tag[9]!='9')+(352,)*(tag[10]!='9')


def install():
    prev.pair.install()
    six.positions=position
    six.cell=cell
    core.allowed=allowed
    core.request=request
    core.factors=factors


def compare(tag,cert,bounds):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=='p']
    jobs={r:price(r) for r in {request(k,code,cut) for k,v in keys}}
    total=sum(v for k,v in keys)
    delta=[]
    def report(prices,w,g):
        assert w==total
        delta.extend(gains(keys,code,prices,w,allowed,position,omit=omitted(tag)))
    n,val=core.check(code,cut,None,cert,bounds,jobs,report=report)
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    credit=saving*10**15//total
    assert n==len(keys) and credit>=0 and len(delta)==296
    return n,val,credit,sum(delta),val+credit+sum(delta)

import gzip,json
def suffixes(tag):
    cases=['99391U0']
    for i in '024':
        cases.append('9'+i+'393K0')
        for f in ('9' if i=='0' else '0123467'):
            cases.append('9'+i+'3'+f+'7K0')
    cases.extend('9939'+e+d+'0' for d in 'FS' for e in '024')
    if tag[1]=='D':
        cases.extend(('99399A0','99390D0'))
        for i in '024':
            cases.extend('9'+i+'39'+e+'D0' for e in ('246' if i=='2' else '24'))
    else:
        cases.extend('9939'+e+d+'0' for d in 'EGT' for e in '024')
    return tuple(cases)


cases=tuple(tag+s for tag in raw if tag[7]=='1' for s in suffixes(tag))
assert len(cases)==len(set(cases))==68


def source(tag):
    return tag if tag[-2] in 'EGT' or (tag[-3:-1]=="7K" and tag[9] in "24") else tag[0]+'D'+tag[2:]


def weights():
    with gzip.open(here/'weights.gz') as stream:index,lists=json.load(stream)
    assert set(index)=={source(k) for k in cases}
    assert set(index.values())==set(range(len(lists)))
    for tag in cases:yield tag,lists[index[source(tag)]]


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base credit increments margin")
    for tag,cert in weights():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
