"""Exclude the half of 100 for 420 in FWF with a proper first witness set."""
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from spare100W import check as m

Q,t,core,cut,six=m.Q,m.t,m.core,m.cut,m.six
code_for,request,price,cell=m.code_for,m.request,m.price,m.cell
compare=m.compare
octaves={"30010","30110","31120","00110"}
quarters=octaves | {"01120","30013","31023"}


def cases():
    for q,h,_,y,s in m.tags:
        for v in "01":
            prefix=q+h+v+y
            for b in ("0123" if prefix+s in quarters else "9"):
                for i in ("01234567" if prefix+s in octaves and b=="0" else "9"):
                    yield prefix+b+i+s


tags=tuple(cases())


def allowed(n,r,code,u,c):
    q,h,v,y,b,i,s=code[-2]
    if n==420:
        return r%12==6+4*int(v)
    if n==280 and b!="9":
        return r%8==2*int(b)
    if n==336 and i!="9":
        return r%6==4 and r%16==2*int(i)
    return m.allowed(n,r,(*code[:-2],q+h+"U"+y+s,code[-1]),u,c)


def position(z,t,j,k,params):
    q,h,v,y,u,i,s=params[-2]
    a,b,c,lost=m.m.position(z,t,j,k,(q+h+s,params[-1]))
    if z and j%3==int(y):
        c+=1
    if not z and t%4!=int(s):
        lost+=1
    if z and t%8==int(i):
        b=min(4,b+1)
    target=420 if z==int(v) and t%2 else 280 if t%4==int(u) else None
    return a,b,c,lost,0,z,int(target is not None)


def install():
    m.install()
    six.positions=position
    core.allowed=allowed


def weights():
    old=m.weights()
    return {tag:old[tag[:2]+"F"+tag[3]+tag[-1]] for tag in tags}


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
