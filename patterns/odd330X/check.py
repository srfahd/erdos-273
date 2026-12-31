"""Location of 330 with large 112, 250 and 270."""
from pathlib import Path
import gzip
import json
import sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from small280V import check as m
Q,core,t,six,cut=m.Q,m.core,m.t,m.six,m.cut
price,request,factors=m.price,m.request,m.factors
position,cell=m.position,m.cell
cases=tuple(q+d+'L'+i+r for q,i in ('00','02','10','30') for d in 'BCDF' for r in 'RS')


def code_for(tag):
    assert tag in cases
    code=m.code_for(tag[:4])
    return (*code[:14],tag[4],*code[14:])


def allowed(n,a,code,u,c):
    if n==330:return a%6==0 if code[14]=='R' else a%2==1
    if n==420:return a%12 in (0,4,10)
    if n==280:return a%2==0
    return m.allowed(n,a,code,u,c)


def install():
    m.install()
    core.allowed=allowed


def weights():
    with gzip.open(here/'weights.gz') as stream:data=json.load(stream)
    assert set(data)=={k for k in cases if k[1] in 'BD'}
    for tag in cases:
        yield tag,data[tag.replace('C','B').replace('F','D')]


def compare(tag,cert,bounds):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=='p']
    jobs={r:price(r) for r in {request(k,code,cut) for k,v in keys}}
    n,val=core.check(code,cut,None,cert,bounds,jobs)
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    credit=saving*10**15//sum(v for k,v in keys)
    assert n==len(keys) and credit>=0
    return n,val,credit,val+credit


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base credit margin")
    for tag,cert in weights():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
