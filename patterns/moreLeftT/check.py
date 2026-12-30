"""Locating 378 and 396 and testing parity at 240 when 270 lies with 30."""
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from left112T import check as first
from thirds420.check import envelope
base,prev,six,cut=first.base,first.prev,first.six,first.cut
cell,raw=first.cell,first.raw


def stages(q,v,m):
    if q==1 or (q,v)==(0,"10") or (q,v)==(0,"11") and m!=378 or (q,v,m)==(3,"10",378):
        yield 3,"a"
        return
    yield 0,"a"
    extras={(0,"00",378): ("h0","h1"), (3,"00",396): ("k",),
            (3,"00",240): ("u0","m"), (3,"11",240): ("v",)}
    for stage in extras.get((q,v,m),("a",)):
        yield 1,stage


tags=tuple(f"{q}-{v}-{m}-{d}-{stage}" for q in (0,1,3) for v in ("00","10","11")
           for m in (378,396,240) for d,stage in stages(q,v,m))


def code_for(tag):
    code=first.code_for(tag)
    d,s=tag.split("-")[-2:]
    return code[:-2]+(int(d),s)+code[-2:]


def allowed(tag,m,r,code,u,c):
    s=code[14]
    if m==int(tag[5:8]):return r%2==1 if m==240 else r%6!=4
    if m==112:
        if s=="u0":return r%16==0
        if s=="m":return r%4==2
        return r%2==0
    if m==378 and s in ("k","v","u0","m"):return r%6==4
    if m==396:
        if s in ("h0","h1"):return r%6==4 and r%4==2*int(s[1])
        if s in ("v","u0","m"):return r%6==4
    return first.allowed(tag,m,r,code[:13]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,b,c,n=first.position(z,t,j,k,params[:6]+params[-2:])
    d,s=params[6:8]
    c+=int(z==1 and j%3==d)
    b+=int(s in ("k","v","u0","m") and z==1 and j==k)
    b=min(4,b+int(s=="u0" and t%8==0))
    return L,b,c,min(n,6-b)


def install():
    first.install()
    six.positions=position
    prev.b.envelope=envelope


if __name__=="__main__":
    base.verify(here,tags,install,code_for,allowed)
