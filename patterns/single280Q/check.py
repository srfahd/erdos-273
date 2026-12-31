"""Price the digit of 280 at the three residual placements of 240, 336 and 420."""
from functools import cache
from pathlib import Path
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from cross3C import check as base
from all296DV.check import gains
from group420.bundle import special
core,t,cut,six,Q,m=base.core,base.t,base.cut,base.six,base.Q,base.m
omitted=base.omitted
cases=tuple('3CL02021'+p+i+'317K'+w+r for w in '01'
            for i in ('24' if w=='0' else '4') for p in '02' for r in 'DFS')
assert len(cases)==len(set(cases))==18


def code_for(tag):
    assert tag in cases
    a=base.code_for(tag[:-1])
    return (*a[:18],tag[8:],*a[19:])


def shorten(code):
    return (*code[:18],code[18][:-1],*code[19:])


def allowed(n,a,code,u,c):
    return base.allowed(n,a,shorten(code),u,c)


def position(z,t,j,k,params):
    mark=params[4]
    a,b,c,s,omit,large,n=base.position(z,t,j,k,(*params[:4],mark[:-1],*params[5:]))
    gain=0
    if t%4==int(mark[0]):
        if not z or mark[-1]=='S':n-=1
        if not z:
            assert not omit and (a+8)==(648 if j%3==0 else 448)
            if mark[-1]=='F':gain=40
            elif mark[-1]=='D' and j%3==0:gain=200
    return a,b,c,s,omit,large,n,gain


@cache
def cell(z,caps,a,b,c,s,omit,large,n,gain):
    H,high,pure,saving=base.cell(z,caps,a,b,c,s,omit,large,n)
    d,e,f=caps
    if gain and d<=a+8:
        assert not z and not omit and n in (0,1)
        def B(i):return Q(max(0,1000*i-7*e),7*(1000-e))
        saving+=Q(gain,1000-d)*(B(b+n+2)-B(b+n+1))
    return H,high,pure,saving


def request(key,code,cut):
    _,z,l,u,d,e=key[:6]
    flag,req=base.request(key,code,cut)
    assert not flag
    if code[18][-1]=='S' and z==1 and l>=3 and u%4==int(code[18][0]):
        if d>208 and 7*(1000-e)>=3000:flag=3
    return flag,req


@cache
def price(req):
    flag,(width,fixed,(z,depths,job))=req
    if not flag:return base.price(req)
    assert flag==3 and z==1 and not width and not fixed and depths==(1,)
    shape,caps,order,bands=job
    swap={280:420,420:280}
    rank=tuple(swap.get(n,n) for n in order)
    row=special((shape,caps,rank,bands),(70,210,420))
    return {n:row[swap.get(n,n)] for n in order}


def install():
    base.install()
    six.positions=position
    six.cell=cell
    core.allowed=allowed
    core.request=request


def source(tag):
    p,i,r,f,e,d,w,j=tag[8:]
    return 'R' if w=='1' else p+i+('S' if j=='S' else 'D')


def weights():
    with gzip.open(here/'weights.gz') as stream:data=json.load(stream)
    assert len(data)==9 and set(data)=={source(k) for k in cases}
    for tag in cases:yield tag,data[source(tag)]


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
