"""Parity of 180 when 88 lies in quarter 3."""
from pathlib import Path
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from tripleDV import check as prev
from all296DV.check import gains
core,t,cut,six,Q,m=prev.core,prev.t,prev.cut,prev.six,prev.Q,prev.m
request,price,cell=prev.request,prev.price,prev.pair.cell
raw=tuple(tag for tag in prev.cases if tag[0]=='3')


def split(tag):
    y,u,e,h=map(int,tag[4:8])
    return '01234' if y==e!=0 and h==1 and u%3==0 else 'R'


cases=tuple(tag+s for tag in raw for s in split(tag))
assert len(cases)==len(set(cases))==196


def source(tag):
    y,u,e,h=map(int,tag[4:8])
    if tag[8]!='R':return m.source(tag[1])+tag[8]
    d=m.source(tag[1])
    if d=="D" and tag[4:8]=="1001":return "DA"
    if y!=e and h:return d+'X'
    if y!=e and d=='D':return 'DZ'
    if y and h and d=='D':return 'DU'
    return d+'Y'+str(h)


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
    if z and str(t%8)==params[4] and a+8<=608:a+=40
    return a,b,c,s,omit,large


def allowed(n,a,code,u,c):
    if n==462:return a%6==4
    if n==280:return a%4==0
    if n==336:return a%12==4
    if n==180:return a%6 not in (0,4)
    if n==400:
        if code[18]=='R':return a%2==0
        return a%16==2*int(code[18])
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
