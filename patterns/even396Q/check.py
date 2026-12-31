"""Place 420 in R0 when 396 is on the half of 28 in quarter 3 of 88."""
from functools import cache
from pathlib import Path
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from tripleDV import check as prev
from all296DV.check import gains
core,t,cut,six,Q,m=prev.core,prev.t,prev.cut,prev.six,prev.Q,prev.m
request,price=prev.request,prev.price
raw=('3CL01010','3CL02020','3DL01010','3FL01010')
cases=tuple(tag+s for tag in raw for s in '01')
assert len(cases)==len(set(cases))==8


def source(tag):
    return m.source(tag[1])+tag[8]


def weights():
    with gzip.open(here/'weights.gz') as stream:data=json.load(stream)
    assert set(data)=={source(k) for k in cases}
    for k in cases:yield k,data[source(k)]


def code_for(tag):
    assert tag in cases
    a=prev.code_for(tag[:8])
    return (*a[:18],tag[8:],*a[18:])


def position(z,t,j,k,params):
    a,b,c,s,omit,large=prev.position(z,t,j,k,(*params[:4],*params[5:]))
    if not z and not t%2 and not j%3 and a+8<=448:a+=200
    if t==3:c+=1
    return a,b,c,s,omit,large,int(z and t%2==int(params[4]))


@cache
def cell(z,caps,a,b,c,s,omit,large,extra):
    H,high,pure,saving=prev.pair.cell(z,caps,a,b,c,s,omit,large)
    if not extra:return H,high,pure,saving
    assert z==1
    H2,high,pure,_=prev.pair.m.mark.cell(z,caps,a+8,b,c,0,False,0,(1,None),shorten=False,rectangle=True)
    assert H==H2
    return H,high,pure,saving


def allowed(n,a,code,u,c):
    h=int(code[18])
    if n==462:return a%6==4
    if n==280:return a%4==0
    if n==336:return a%12==4
    if n==180:return a%12==0
    if n==400:return a%2==0
    if n==240:return a%6==0
    if n==352:return a%16==6
    if n==420:return a%12==4+6*h
    return prev.allowed(n,a,(*code[:18],*code[19:]),u,c)


def omitted(tag):
    return (352,)


def install():
    prev.pair.install()
    six.positions=position
    six.cell=cell
    core.allowed=allowed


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
