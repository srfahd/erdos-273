"""Separate 240 and 270 in the remaining T30 case by placing 198 and 396."""
from pathlib import Path
import gzip,json,sys
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from narrow240W import check as m
core,cut,Q,t=m.core,m.cut,m.Q,m.t
price,request,cell=m.price,m.request,m.cell
tags=("J33099","J37099")+tuple("J3"+e+k+yh
      for k in "24" for e,parts in (("3",("09","19")),("7",("90","01","11")))
      for yh in parts)


def code_for(tag):
    assert tag in tags
    e,k,y,h=map(int,tag[2:])
    code=m.m.first.code_for("L30"+str(k))
    return (*code[:-2],(y,h),("J",3,e),*code[-2:])


def allowed(n,r,code,u,c):
    y,h=code[-4]
    if n==396 and h!=9:return r%12==4+6*h
    return m.allowed(n,r,code,u,c)


def position(z,t,j,k,params):
    y,h=params[-4]
    a,b,c,s,w=m.position(z,t,j,k,params)
    return a,b,c+int(z and j%3==y),s,w


def install():
    m.install()
    t.prev.positions=position
    core.allowed=allowed


def weights():
    with gzip.open(here/'weights.gz') as stream:data=json.load(stream)
    assert set(data)=={k[:4]+k[5] for k in tags}
    return {k:data[k[:4]+k[5]] for k in tags}


def compare(tag,cert,bounds):
    code=code_for(tag)
    tests=[(k,v) for k,v in cert if k[0]=="p"]
    jobs={r:price(r) for r in {request(k,code,cut) for k,v in tests}}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in tests)
    assert len(tests)==count
    credit=saving*10**15//sum(v for k,v in tests)
    return count,val,credit,val+credit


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
