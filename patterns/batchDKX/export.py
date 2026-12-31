"""Integer comparisons on the surviving placements of 336 and 352."""
from pathlib import Path
import sys
import json,gzip

from math import gcd

if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from supportDKX import check as m
from gridDV.grid import live
core,cut,t,source=m.core,m.cut,m.t,m.source
price,request,cell,factors=m.price,m.request,m.cell,m.factors
L=10**13
axes=(280,400,420,448,540,600,660,672,750,756)
support={}
for line in (m.here/"signed.txt").read_text().splitlines()[9:-1]:
    n,d,*r=map(int,line.split())
    assert gcd(48,n)%d==0
    support[n]=(d,set(r))
assert len(support)==46
support[810]=(6,{4})
support[540]=(12,{0,10,11})


def parents():
    for q,i in ("00","02","30"):
        for h in "01":
            for s in ("04" if q=="0" else "37"):
                for r in "0246":
                    if i!=r:yield q+"XL"+i+h+s+r


def parent(tag):return tag[:5]+(tag[5] if tag[:5]=="3XL01" else "9")


def code_for(tag):
    code=m.code_for(parent(tag))
    return (*code[:22],int(tag[5]),int(tag[6]),*code[22:])


def position(z,t,j,k,params):
    a,b,c,omit=m.position(z,t,j,k,(*params[:8],*params[10:]))
    s,i=params[8:10]
    if params[7]==9 and t%16==s:c+=1
    if z and t%8==i:b=min(5,b+1)
    return a,b,c,omit


def allowed(n,a,code,v,c):
    if n==336:return a%12==4 and a%16==2*code[23]
    if n==352:return a%16==2*code[22]
    if not m.allowed(n,a,code,v,c):return False
    if n in support:
        d,r=support[n]
        return a%d in r and any((a-x)%gcd(144,n)==0 for x in live)
    return True


def install():
    m.install()
    m.dg.prev.prev.prev.m.six.positions=position
    core.allowed=allowed


def compare(tag,cert,bounds,label):
    code=code_for(tag)
    tests=[(k,v) for k,v in cert if k[0]=="p"]
    jobs={r:price(r) for r in {request(k,code,cut) for k,v in tests}}
    credit=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in tests)
    data={}
    def report(prices,w,gap):
        assert w==sum(v for k,v in tests)
        gain={}
        for n in axes:
            d=gcd(n,48)
            f=prices[n]
            R=[x for x in range(gcd(n,144)) if allowed(n,x,code,None,cut)]
            top=max(f[x] for x in R)
            assert all(f[x]>=0 for x in R)
            gain[str(n)]={str(i):min((top-f[x])*L//(core.S*w) for x in R if x%d==i)
                          for i in sorted({x%d for x in R})}
        data.update(source=label,base=(gap+credit)*L//w,gain=gain)
    core.check(code,cut,None,cert,bounds,jobs,report=report)
    return data


def run(bounds):
    old=dict(m.weights())
    with gzip.open(here/"weights.gz") as stream:new=json.load(stream)
    assert len(new)==26 and set(new)<=set(parents())
    for tag in parents():
        rows=[compare(tag,old[parent(tag)],bounds,"support")]
        if tag in new:rows.append(compare(tag,new[tag],bounds,"refined"))
        yield tag,rows


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print(json.dumps(dict(run(bounds)),indent=1))
