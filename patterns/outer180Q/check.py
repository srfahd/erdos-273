"""An address restriction on 352 when 180 lies in the progression of 42."""
from pathlib import Path
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from tripleDV import check as prev
from all296DV.check import gains
core,t,cut,six,Q,m=prev.core,prev.t,prev.cut,prev.six,prev.Q,prev.m
request,price,cell=prev.request,prev.price,prev.pair.cell
raw=tuple(tag for tag in prev.cases if tag[0]=='3' and tag[4]==tag[6] and tag[5] in '03')
assert len(raw)==22


def split(tag):
    y,u,e,h=map(int,tag[4:8])
    return tuple(s+j for s in ('H13' if h and y else 'R') for j in '012')


cases=tuple(tag+s for tag in raw for s in split(tag))
assert len(cases)==len(set(cases))==102


def source(tag):
    y,u,e,h=map(int,tag[4:8])
    d=m.source(tag[1])
    if tag[8]=='R':return d+'R'+str(h)
    if d=='D' and tag[8]=='1' and tag[9]!='1':return 'D10'
    return d+tag[8]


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
    s400=params[4]
    if z:
        if t%2==1 and j%3==int(s400[1]) and a+8<=448:a+=200
        if str(t%8)==s400[0] and a+8<=608:a+=40
    return a,b,c,s,omit,large


def allowed(n,a,code,u,c):
    if n==462:return a%6==4
    if n==280:return a%4==0
    if n==336:return a%12==4
    if n==180:return a%12==10
    if n==352:return a%8!=6
    if n==400:
        if code[18][0]=='R':return a%2==0
        if code[18][0]=='H':return a%4==0
        return a%16==2*int(code[18][0])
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
