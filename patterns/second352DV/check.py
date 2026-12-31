"""Locating 352 in the quarter of 88 in case 02."""
from pathlib import Path
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from all296DV import check as prev
m,core,t,cut,types=prev.m,prev.core,prev.t,prev.cut,prev.types
request,price,cell=prev.request,prev.price,prev.cell
alltags=tuple(tag for tag in m.cases if tag[0]=='0' and tag[4]==tag[6] and not int(tag[5])%3)
assert len(alltags)==44
raw=tuple(k for k in alltags if k[3]=='2')


def split(tag):
    return ('09','29','6N','63') if tag[7]=='0' else ('90','92','96','29','01','03','61','63')


cases=tuple(tag+s for tag in raw for s in split(tag))
assert len(cases)==len(set(cases))==132


def source(tag):
    return m.m.source(tag[1])+tag[7:]


def code_for(tag):
    code=m.code_for(tag[:8])
    return (*code[:18],tag[8:],*code[18:])


def position(z,t,j,k,params):
    a,b,c,s,drop,large=prev.position(z,t,j,k,(*params[:4],*params[5:]))
    r,f=params[4]
    if z and str(t%8)==r:b=min(5,b+1)
    if z and str(t%8)==f and a+8<=608:a+=40
    assert b<=5 and c<=5
    return a,b,c,s,drop,large


def allowed(n,a,code,u,c):
    r,f=code[18]
    if n==336:return a%12==4 and (r=='9' or a%16==2*int(r))
    if n==400:
        if f=='N':return a%8 in (0,2,4)
        if f=='H':return a%4==0
        return a%2==0 and (f=='9' or a%16==2*int(f))
    if n==352:return a%8!=0
    return prev.allowed(n,a,(*code[:18],*code[19:]),u,c)


def install():
    prev.install()
    m.six.positions=position
    core.allowed=allowed


def compare(tag,cert,bounds):
    code=code_for(tag)
    omit=(336,) if tag[8]!="9" else ()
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
    assert len(data)==24 and set(data)=={source(k) for k in cases}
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
