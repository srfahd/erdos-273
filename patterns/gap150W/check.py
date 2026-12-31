"""Exclude even or absent 270 under the common digit hypothesis of same150W."""
from functools import cache
from pathlib import Path
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from same150W import check as m
from charge462V.check import cell as cost
from all296DV.check import gains
Q,t,core,cut,six=m.Q,m.t,m.core,m.cut,m.six
code_for=m.code_for
from end0BCDV import check as both


def request(k,code,cut):
    z,job=m.request(k,code,cut)
    _,_,l,u=k[:4]
    i,h,y,e,j=map(int,code[-2][1:])
    flag=0 if z!=1 else int(e!=9 and y!=9 and j!=9 and y!=j and l>=2 and u%2==e)+2*int(h%3!=0)
    return flag,z,job

@cache
def price(req):
    flag,z,job=req
    if not flag:return m.price((z,job))
    assert z==1 and job[3][0]==job[3][1]
    return both.price((flag,((),(),(z,(1,),job))))

def allowed(n,r,code,u,c):
    tag=code[-2]
    q,i,h,y,e,j=tag
    if n==112:return r%2==0 if i=="9" else r%16==2*int(i)
    if n==240:return r%6 in (0,4)
    if n==270:return r%2==1
    if n==250:return r%2==0
    if n==396 and e!="9":return r%12==4+6*int(e)
    if n in (198,330,336,378,396,462):return r%6==4
    return m.m.allowed(n,r,(*code[:-2],tag[0]+"X",code[-1]),u,c)

def position(z,t,j,k,params):
    tag=params[-2]
    q,i,h,y,e,J=tag
    i,h,y,e,J=map(int,(i,h,y,e,J))
    a,b,c,_=m.m.position(z,t,j,k,(tag[0]+"X", *params[1:]))
    a+=8
    b+=int(t%8==i)+z*(j==h)
    c+=z*((j%3==y)+((j%3,t%2)==(J,e)))
    return a,min(4,b),c,z

def tariff(z,t,j,k,params):
    a,b,c,_=position(z,t,j,k,params)
    assert z==1
    return a-8,b,c,0,False,True

@cache
def cell(z,caps,a,b,c,mark):
    if not z:return m.cell(z,caps,a,b,c,mark)
    assert 7*(1000-caps[1])>=2000
    return cost(z,caps,a,b,c,2,0)

def install():
    m.install()
    six.positions=position
    six.cell=cell
    core.allowed=allowed
    core.request=request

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
    "000099": 6,
    "000109": 7,
    "000110": 8,
    "000111": 8,
    "000112": 8,
    "001999": 5,
    "019999": 1,
    "020099": 10,
    "020109": 11,
    "020110": 12,
    "020111": 12,
    "020112": 12,
    "021999": 9,
    "039999": 2,
    "190999": 0,
    "191999": 0,
    "300099": 14,
    "300100": 15,
    "300101": 17,
    "300102": 15,
    "300110": 16,
    "300111": 16,
    "300112": 18,
    "301999": 13,
    "319999": 3,
    "339999": 4,
}


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert len(lists)==26 and set(lists.values())==set(range(len(data)))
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
