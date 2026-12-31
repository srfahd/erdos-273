"""Joint lift exclusions in both large regions."""
from pathlib import Path
from functools import cache
from math import gcd
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from grouped40V import check as m
from n5V.check import virtual
Q,t,core,cut,six=m.Q,m.t,m.core,m.cut,m.six

def code_for(tag):
    return (*m.prev.code_for("101")[:-1],tag,"101")


def allowed(n,r,code,u,c):
    tag=code[-2]
    if n==270:return r%6==4
    if n==250:return r%2==0
    return m.allowed(n,r,(*code[:-2],tag[:2],code[-1]),u,c)

def position(z,t,j,k,params):
    q,path=params[-2][:2]
    a,b,c,_=m.position(z,t,j,k,(q+path,params[-1]))
    a+=8
    return a,b,c,1-z+t%2

from proper100W.check import cell as single
from cut100W.check import cell as strong

@cache
def cell(z,caps,a,b,c,k):
    if not z:return *strong(z,caps,a,b,c,k,0,0,0)[:3],Q()
    return *single(z,caps,a,b,c,k)[:3],Q()

def ratio(key):
    _,z,l,u,d,*rest=key
    if z>=2:return 0
    if z:return int(l>=2 and u%2 and d<=(448 if l>=3 and u%4==1 else 248))
    if d>(440 if l==1 else 480 if u%2 else 640):return 0
    return 1+int(l>=2 and u%2)

def request(k,code,cut):
    job,strip,delta=m.prev.x.request(k,code,cut)
    assert not strip and not delta
    return k[1],ratio(k),job

@cache
def price(row):
    z,r,job=row
    vals=m.price((z,(1,),job))
    if not r:return vals
    if z:
        from ninthFV.check import ordinary
        shape,caps,order,bands=job
        first=(70,210)+tuple(m for m in order if m not in (70,210))
        extra=ordinary((shape,caps,first,bands),(70,210),1)
    else:extra=virtual(job)
    return {n:((4-r)*x+r*extra[n]+3)//4 for n,x in vals.items()}

def install():
    m.install()
    six.positions=position
    six.cell=cell
    core.allowed=allowed
    core.request=request

tags=tuple(q+j+s for q in "013" for s in ("A" if q!="3" else "AX") for j in "BC")

def weights():
    with gzip.open(here/'weights.gz') as stream:data=json.load(stream)
    assert set(data)=={k[::2] for k in tags}
    return {k:data[k[::2]] for k in tags}

def good(n,i):
    if n==280:return i%2==0
    return i%6 in ((0,4) if n in (240,420) else (4,))

def compare(tag,cert,bounds):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req={request(k,code,cut) for k,v in keys}
    jobs={r:price(r) for r in req}
    total=sum(v for k,v in keys)
    modules={"0A":(240,280,330,336,378,420),"1A":(),"3A":(240,280,336,378,420),"3X":(330,)}[tag[::2]]
    floors={}
    def report(prices,w,g):
        assert w==total
        for n in modules:
            row=prices[n]
            assert all(allowed(n,r,code,None,cut) for r in range(gcd(n,144)))
            peak=max(row.values())
            bad=max([0]+[v for r,v in row.items() if not good(n,r)])
            floors[n]=(g+Q(peak-bad,core.S))*10**15//w
    count,val=core.check(code,cut,None,cert,bounds,jobs,report=report)
    assert set(floors)==set(modules)
    return count,val,min(floors.values()) if floors else val

if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base least")
    for tag,cert in weights().items():
        row=compare(tag,cert,bounds)
        print(tag,*row,flush=True)
        assert row[-1]>0
