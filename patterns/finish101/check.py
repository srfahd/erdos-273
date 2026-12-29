"""The last sixteenth of 352 under orientation 101 in 555T."""

from functools import cache
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from demand270 import check as d

core, first, prev, six, Q=d.core,d.first,d.prev,d.six,d.Q
cut="555T"
tags=("X","Y","G","Z","00","01","02","10","11","12")


def code_for(tag):
    return (*prev.code_for("101"),tag)


def allowed(m,r,code,u,c):
    tag=code[-1]
    if m==88:return r%8==6
    if m==112:return r%16==0
    if m==250:return r%2==0
    if m==270:return r%6==0
    if m==352:return r%16==6
    if m==330:return (r%6==4)==(tag!="X")
    if m==198 and tag!="X":return (r%6==4)==(tag!="Y")
    if m==396:
        if tag=="Z":return r%6!=4
        if tag.isdecimal():return r%6==4 and r%4==2*int(tag[0])
    return prev.allowed(m,r,code[:-1],u,c)


def position(z,t,j,k,params):
    tag=params[-1]
    q=t%8
    a,b,c=prev.position(z,t,j,k,params[:-1])
    a+=8+200*(z==0 and j==0)
    b+=int(q==0)
    c+=int(q%4==3)+int(t==3)
    if z==1:
        if tag=="G":c+=int(j%3==0)
        if tag.isdecimal():
            c+=int(j%3==1)+int(q%2==int(tag[0]) and j%3==int(tag[1]))
    return a,b,c,int(z==1 and tag!="X")


@cache
def cell(z,caps,a,b,c,r):
    if z==1:
        return d.marked(z,caps,a,b,c,0,r)
    return d.cell(z,caps,a,b,c)


def install():
    d.install()
    six.positions=position
    six.cell=cell
    core.allowed=allowed


def test(tag,bounds):
    code=code_for(tag)
    cert=json.load(gzip.open(here/(tag+".gz")))
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req=[d.request(k,code,cut) for k,v in keys]
    jobs={k:d.price(k) for k in set(req)}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    weight=sum(v for k,v in keys)
    credit=sum(v*prev.t.envelope(z,l,u,(a,b,c),code)[3]
               for (_,z,l,u,a,b,c,order),v in keys)
    extra=credit*10**15//weight
    first.price.cache_clear()
    return tag,count,sum(g for z,(k,g) in req),val,extra,val+extra


if __name__=="__main__":
    assert sys.argv[3] in ("--fast","--signed")
    if "--paired" in sys.argv[4:]:
        from pairedFast import accel
        accel.install(first)
    assert set(tags)=={p.stem for p in here.glob("*.gz")}
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests grouped base credit margin")
    for tag in tags:
        row=test(tag,bounds)
        print(*row,flush=True)
        assert row[-1]>0
