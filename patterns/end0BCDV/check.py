"""Two unions with a variable ternary discount in the progression of 42."""
from functools import cache
from fractions import Fraction as Q
import gzip,json,sys
from itertools import product
from pathlib import Path
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from restore112DV import check as m
from pairedFast import accel
core,m0,t,cut=m.core,m.m,m.t,m.cut
cases=tuple("0"+d+"L9"+y+j+e+h for d,h,e,y in product("BC","01","012","012")
            if d=="C" or e+y in ("00","01","10","11","12")
            for j in ("0312" if d=="B" else "0142"))
assert len(set(cases))==len(cases)==112


def code_for(tag):
    assert tag in cases
    old=m0.code_for(tag[:4])
    return (*old[:14],*map(int,tag[4:]),*old[14:])


def position(z,t,j,k,params):
    a,b,c,s,omit,large=m0.position(z,t,j,k,params[4:])
    y,u,e,h=params[:4]
    if z:
        b+=int(j==u)
        c+=int(j%3==y)+int(j%3==e and t%2==h)
    return a,b,c,s,omit,large


def allowed(n,a,code,v,c):
    if n in (432,576,1152):return a%2==1
    if n==396:return a%6==4 and a%4==2*code[17]
    return m.allowed(n,a,code,v,c)


@cache
def cell(z,caps,a,b,c,s,omit,large):
    if not z:return m0.cell(z,caps,a,b,c,s,omit,large)
    assert large and not s and not omit and a<=640 and b<=5 and c<=6
    H,high,pure,_=m.mark.cell(z,caps,a+8,b,c,0,False,0,(0,None),shorten=False,rectangle=True)
    d,e,f=caps
    B=lambda j:Q(max(0,(b+j)*1000-7*e),7*(1000-e))
    C=lambda j:Q(max(0,(c+j)*1000-11*f),11*(1000-f))
    W=Q(200-min(160,max(0,d-a-8)),1000-d)
    v=Q(200,1000-d)
    assert 0<W<=v<=1-H
    saving=C(0)*((1-H)*B(0)+W*(B(2)-B(0)))+B(0)*v*(C(1)-C(0))
    return H,high,pure,saving


def request(key,code,cut):
    _,z,l,u=key[:4]
    y,j,e,h=code[14:18]
    flag=int(z==1 and y!=e and l>=2 and u%2==h)+2*int(z==1 and j%3!=0)
    return flag,m0.request(key,code,cut)


@cache
def price(req):
    flag,originalReq=req
    if not flag:return m0.price(originalReq)
    width,fixed,(z,depths,job)=originalReq
    shape,caps,order,bands=job
    assert not width and not fixed and z==1 and depths==(1,)
    missing=(396,)*(flag&1)+(378,)*(flag>>1)
    order=tuple(n for n in order if n not in missing)+missing
    choices={1:((3,2,2),(3,1,2)),2:((5,2,2),(1,2,1)),3:((3,2,2),(2,1,2),(1,1,1))}
    # Only the outer strip with neither extension receives the excess discount.
    k=choices[flag][0][0]
    def trial(a,b):
        old=accel.mixed[198],accel.mixed[126]
        lo,hi=bands
        rate=tuple(r+(s-r)*6/k for r,s in zip(lo,hi)) if a==b==2 else lo
        assert all(0<=r<=s<=r+6*(s-r)<=1 and r<=v<=1 for r,s,v in zip(lo,hi,rate))
        try:
            accel.mixed[198]=(1,a,0,0,1)
            accel.mixed[126]=(1,b,0,1,0)
            return accel.task((shape,caps,order,(lo,rate)))
        finally:
            accel.mixed[198],accel.mixed[126]=old
    rows=[(d,trial(a,b)) for d,a,b in choices[flag]]
    return {n:0 if n in missing else (sum(d*f[n] for d,f in rows)+5)//6 for n in order}

def install():
    m.install()
    m.six.positions=position
    m.six.cell=cell
    core.allowed=allowed
    core.request=request


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)=={"0","1"}
    for tag in cases:yield tag,data[tag[-1]]


def compare(tag,cert,bounds):
    code=code_for(tag)
    tests=[(k,v) for k,v in cert if k[0]=='p']
    jobs={r:price(r) for r in {request(k,code,cut) for k,v in tests}}
    n,val=core.check(code,cut,None,cert,bounds,jobs)
    weight=sum(v for _,v in tests)
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in tests)
    credit=saving*10**15//weight
    assert n==len(tests) and credit>=0
    return n,val,credit,val+credit


if __name__=='__main__':
    assert sys.argv[3:] in (['--signed'],['--fast'])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print('case tests base credit margin')
    for tag,cert in weights():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
