"""Exclude the digit of 150 for 270 with a proper first set and G on 100."""
from pathlib import Path
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from more100W import check as m
from cut100W.check import cell
Q,t,core,cut,six=m.Q,m.t,m.core,m.cut,m.six
code_for,request,price=m.code_for,m.request,m.price

def allowed(n,r,code,u,c):
    q,path,d,p,s=code[-2]
    if n==330:return r%6==4
    if n==198:return r%6==4
    tag=q+path+s
    return m.allowed(n,r,(*code[:-2],tag,code[-1]),u,c)

def position(z,t,j,k,params):
    q,path,d,p,s=params[-2]
    a,b,c,lost=m.position(z,t,j,k,(q+path+s,params[-1]))
    if z and p==str(j%3):c+=1
    r=40*int(not z and not j and t%4!=int(s))
    return a-r,b,c,lost,r,z,0


tags=tuple(q+j+"F"+p+s for s in "03" for q in ("0123" if s=="0" else "013")
           for j in "01" for p in ("01" if j=="0" else "012"))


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
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    return count,val,credit,val+credit


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)=={"00","20","30","03","33"}
    old=m.weights()
    return {k:old["1A"+k[-1]] if k[0]=="1" else data[k[0]+k[-1]] for k in tags}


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
