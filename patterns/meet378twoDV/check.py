"""The thirds at 126 and 378 agree in subcase 02."""
from pathlib import Path
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from all296DV import check as prev
m,core,t,cut,types=prev.m,prev.core,prev.t,prev.cut,prev.types
request,price,cell=prev.request,prev.price,prev.cell
raw=tuple(tag for tag in m.cases if tag[0]+tag[3]=='02' and tag[4]==tag[6] and int(tag[5])%3)
cases=tuple(tag+s for tag in raw for s in '026')
omit=(336,)


def source(tag):
    return m.m.source(tag[:4])+tag[7:]


def code_for(tag):
    code=m.code_for(tag[:8])
    return (*code[:18],int(tag[8]),*code[18:])


def position(z,t,j,k,params):
    a,b,c,s,drop,large=prev.position(z,t,j,k,(*params[:4],*params[5:]))
    b+=int(z==1 and t%8==params[4])
    assert b<=5 and c<=5
    return a,b,c,s,drop,large


def allowed(n,a,code,u,c):
    if n==336:return a%6==4 and a%16==2*code[18]
    if n==400:return a%2==0
    return prev.allowed(n,a,(*code[:18],*code[19:]),u,c)


def install():
    prev.install()
    m.six.positions=position
    core.allowed=allowed


def compare(tag,cert,bounds):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=='p']
    jobs={r:price(r) for r in {request(k,code,cut) for k,v in keys}}
    total=sum(v for k,v in keys)
    delta=[]
    def report(prices,w,g):
        assert w==total
        delta.extend(prev.gains(keys,code,prices,w,allowed,position,omit))
    n,val=core.check(code,cut,None,cert,bounds,jobs,report=report)
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    credit=saving*10**15//total
    assert n==len(keys) and credit>=0 and len(delta)==296
    return n,val,credit,sum(bool(v) for v in delta),sum(delta),val+credit+sum(delta)


def weights():
    with gzip.open(here/'weights.gz') as stream:data=json.load(stream)
    assert len(cases)==126 and len(data)==12 and set(data)=={source(k) for k in cases}
    for k in cases:yield k,data[source(k)]


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base credit positive gains margin")
    for tag,cert in weights():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
