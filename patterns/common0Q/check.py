"""Exclude one common third for 126,198,378,396 when 180 lies in the progression of 30 on the half of 28."""
from pathlib import Path
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from tripleDV import check as prev
from all296DV.check import gains
core,t,cut,six,Q,m=prev.core,prev.t,prev.cut,prev.six,prev.Q,prev.m
cell=prev.pair.cell
raw=tuple(tag for tag in prev.cases if tag[0]!='1' and tag[4]==tag[6]=='0' and tag[5] in '03')


def split(tag):
    return '024' if tag[0]=='3' and tag[7]=='1' else '9'


cases=tuple(tag+s+j for tag in raw for s in split(tag) for j in ('01' if tag[1] in 'DF' else '0'))
assert len(raw)==30 and len(cases)==len(set(cases))==56


def source(tag):
    return m.source(tag[:4])+tag[7:9]


def weights():
    with gzip.open(here/'weights.gz') as stream:data=json.load(stream)
    assert set(data)=={source(k) for k in cases}
    for k in cases:yield k,data[source(k)]


def code_for(tag):
    a=prev.code_for(tag[:8])
    return (*a[:18],*map(int,tag[8:]),*a[18:])


def position(z,t,j,k,params):
    i,v=params[4:6]
    a,b,c,d,omit,large=prev.position(z,t,j,k,(*params[:4],*params[6:]))
    if not z and not t%2 and j%3==v and a==440:a+=200
    if z and t%8==i:b=min(5,b+1)
    return a,b,c,d,omit,large


def allowed(n,a,code,u,c):
    i=code[18]
    if n==462:return a%6==4
    if n==180:return a%12==0
    if n==280:return a%4==0
    if n==336:return a%12==4 and (i==9 or a%16==2*i)
    if n==400:return a%2==0
    return prev.allowed(n,a,(*code[:18],*code[20:]),u,c)


request,price=prev.request,prev.price


def install():
    prev.pair.install()
    six.positions=position
    core.allowed=allowed
    core.request=request


def omitted(tag):
    return (336,)*(tag[8]!='9')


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
