"""Exclude even or absent 250 under the common digit hypothesis of same150W."""
from functools import cache
from pathlib import Path
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))

from gap150W import check as m
from all296DV.check import gains
Q,t,core,cut,six=m.Q,m.t,m.core,m.cut,m.six
code_for,request,price,cell=m.code_for,m.request,m.price,m.cell


def allowed(n,r,code,u,c):
    if n==270:return r%6 in (0,4)
    if n==250:return r%2==1
    return m.allowed(n,r,code,u,c)


def position(z,t,j,k,params):
    a,b,c,r=m.position(z,t,j,k,params)
    return a-8,b,c,r


def tariff(z,t,j,k,params):
    a,b,c,_=position(z,t,j,k,params)
    assert z==1
    return a-8,b,c,0,False,True


def install():
    m.install()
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
        delta.extend(gains(keys,code,prices,w,allowed,tariff))
    n,val=core.check(code,cut,None,cert,bounds,jobs,report=report)
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    credit=saving*10**15//total
    assert n==len(keys) and credit>=0 and len(delta)==296
    return n,val,credit,sum(bool(v) for v in delta),sum(delta),val+credit+sum(delta)

lists={
    "000099": 10,
    "000100": 12,
    "000101": 12,
    "000102": 12,
    "000110": 13,
    "000111": 13,
    "000112": 13,
    "001999": 11,
    "019999": 15,
    "020099": 6,
    "020100": 8,
    "020101": 8,
    "020102": 8,
    "020110": 9,
    "020111": 9,
    "020112": 9,
    "021999": 7,
    "039999": 16,
    "190999": 14,
    "191999": 14,
    "300099": 0,
    "300100": 2,
    "300101": 2,
    "300102": 2,
    "300110": 3,
    "300111": 4,
    "300112": 5,
    "301999": 1,
    "319999": 17,
    "339999": 18,
}


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert len(lists)==30 and set(lists.values())==set(range(len(data)))
    return {tag:data[i] for tag,i in lists.items()}


if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base credit gains margin")
    for tag,cert in weights().items():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
