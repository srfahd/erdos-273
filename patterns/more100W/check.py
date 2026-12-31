"""Simultaneous positions for the proper first set after locating 250 and 270."""
from pathlib import Path
from math import gcd
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from proper100W import check as m
from cut100W.check import cell as left
Q,t,core,cut,six=m.Q,m.t,m.core,m.cut,m.six
code_for,request,price=m.code_for,m.request,m.price
tags=tuple(q+s+j for s in "A01" for j in "03" for q in ("0123" if j=="0" else "013"))
labels=(240,280,336,378,420)


def good(n,r):
    if n==280:return r%2==0
    return r%6 in ((4,) if n in (336,378) else (0,4))


def allowed(n,r,code,u,c):
    if n==270:return r%6==0
    if n==250:return r%2==0
    if code[-2][1]!='A':
        if n in labels:return good(n,r)
        if n==330:return r%6!=4
    return m.allowed(n,r,code,u,c)


def position(z,t,j,k,params):
    q,path,s=params[-2]
    a,b,c,lost=m.position(z,t,j,k,(q+"X"+s,params[-1]))
    a+=8+200*int(not z and not j)
    b+=z*int(path==str(j))
    return a,b,c,lost


def cell(z,caps,a,b,c,k):
    if z:return m.cell(z,caps,a,b,c,k)
    return left(z,caps,a,b,c,k,0,0,0)


def install():
    m.install()
    six.positions=position
    six.cell=cell
    core.allowed=allowed


def compare(tag,cert,bounds):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    jobs={r:price(r) for r in {request(k,code,cut) for k,v in keys}}
    total=sum(v for k,v in keys)
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    credit=saving*10**15//total
    floors={}
    def report(prices,w,g):
        assert total==w
        if tag[1]!="A":return
        for n in labels:
            row=prices[n]
            assert all(allowed(n,r,code,None,cut) for r in range(gcd(n,144)))
            peak=max(row.values())
            bad=max([0]+[v for r,v in row.items() if not good(n,r)])
            floors[n]=(g+Q(peak-bad,core.S))*10**15//w+credit
    count,val=core.check(code,cut,None,cert,bounds,jobs,report=report)
    if tag[1]=="A":assert set(floors)==set(labels)
    return count,val,credit,min(floors.values()) if floors else val+credit


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)=={k for k in tags if k[1]!="1"}
    return {k:data[k[0]+("0" if k[1]=="1" else k[1])+k[2]] for k in tags}


if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base credit margin")
    for tag,cert in weights().items():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
