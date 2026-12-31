"""An exclusion for 180 in R1 with 112 on eighth 2."""
from pathlib import Path
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from tripleDV import check as prev
from all296DV.check import gains
core,t,cut,six,Q,m=prev.core,prev.t,prev.cut,prev.six,prev.Q,prev.m
request,price,cell=prev.request,prev.price,prev.pair.cell
raw=tuple(tag for tag in prev.cases if tag[:1]=='0' and tag[3]=='2' and tag[4]==tag[6] and tag[5] in '03')
cases=tuple(tag+j for tag in raw for j in '012')
assert len(raw)==22 and len(cases)==len(set(cases))==66


def source(tag):
    y,u,e,h,j=map(int,tag[4:])
    d=m.source(tag[1])
    if tag in ('0BL210112','0BL213112'):return 'B4'
    if tag=='0CL220210':return 'C4'
    if tag=='0DL210112':return 'D4'
    if not h:return d+'0'
    if not y:return d+'1'
    if d=='D' and j==1:return 'D3'
    return d+'2'


def weights():
    with gzip.open(here/'weights.gz') as stream:data=json.load(stream)
    assert set(data)=={source(k) for k in cases}
    for k in cases:yield k,data[source(k)]


def code_for(tag):
    assert tag in cases
    a=prev.code_for(tag[:8])
    return (*a[:18],tag[8],*a[18:])


def position(z,t,j,k,params):
    a,b,c,s,omit,large=prev.position(z,t,j,k,(*params[:4],*params[5:]))
    if z and t%2 and j%3==int(params[4]) and a+8<=448:a+=200
    return a,b,c,s,omit,large


def allowed(n,a,code,u,c):
    if n==462:return a%6==4
    if n==280:return a%4==0
    if n==336:return a%12==4
    if n==180:return a%12==10
    if n==400:return a%2==0
    return prev.allowed(n,a,(*code[:18],*code[19:]),u,c)


def install():
    prev.pair.install()
    six.positions=position
    core.allowed=allowed


def compare(tag,cert,bounds):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=='p']
    jobs={r:price(r) for r in {request(k,code,cut) for k,v in keys}}
    total=sum(v for k,v in keys)
    delta=[]
    def report(prices,w,g):
        assert w==total
        delta.extend(gains(keys,code,prices,w,allowed,position))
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
