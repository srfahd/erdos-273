"""Place 112, 240 and 396 when 40 shares the digit of 150."""
from pathlib import Path
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from same60W import check as m
Q,t,core,cut,six=m.Q,m.t,m.core,m.cut,m.six
tags=tuple(q+m for q in "013" for m in ("112","240","396") if q+m!="3396")+("33960","33961")


def code_for(tag):
    code=m.code_for(tag[0]+"L")
    return (*code[:-2],tag,*code[-2:])


def allowed(n,r,code,u,c):
    tag=code[-3]
    if n==270:return r%6==0
    if n in (250,280):return r%2==0
    if n in (198,330):return r%6==4
    if n==420:return r%12 in (0,4,10)
    if n==int(tag[1:4]):return r%6!=4 if n==396 else r%2==1
    if len(tag)==5:
        if n==336:return r%48==16
        if n==378:return r%6==4
    return m.allowed(n,r,code,u,c)


def position(z,t,j,k,params):
    tag=params[-3]
    a,b,c,_=m.position(z,t,j,k,params)
    y=int(z==j==0)
    s=40*int(not z and t%4==1)
    if z and len(tag)==5:
        b=min(4,b+int(j==int(tag[4]))+int(t%8==0))
    return a+8+200*y-s,b,c,1+z-y,s


from ninth150W.check import request, price, cell


def install():
    m.install()
    six.positions=position
    six.cell=cell
    core.allowed=allowed
    core.request=request


def compare(tag,cert,bounds):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req={request(k,code,cut) for k,v in keys}
    jobs={r:price(r) for r in req}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    credit=saving*10**15//sum(v for k,v in keys)
    return count,val,credit,val+credit


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)=={k[:4] for k in tags}
    return {k:data[k[:4]] for k in tags}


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
