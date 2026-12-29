"""Binary orientation and location of 270 under the local omission of 70."""

from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from demand270 import check as d

core, first, six, Q, prev = d.core,d.first,d.six,d.Q,d.prev
names = ("000","001","010","011","100","110","C")
tags = tuple(t+"-"+k for t in names for k in ("R","L0","L1")
             if k!="R" or t in ("000","001","C"))
cases = [("555T",tag) for tag in tags]+[("553T","C-"+k) for k in ("R","L0","L1")]


def unpack(tag):
    name, location = tag.split("-")
    z,j = {"R":(0,0),"L0":(1,0),"L1":(1,1)}[location]
    return name,*prev.orientation(name),z,j


def allowed(m,r,code,u,c):
    name,s,h,p,z,j = unpack(code[-1])
    if m==270:
        return r%6==4*z
    return prev.allowed(m,r,prev.code_for(name),u,c)


def position(z,t,j,k,params):
    name,s,h,p,y,n = unpack(params[-1])
    a,b,c = prev.position(z,t,j,k,(name,))
    return a+200*(z==y and j==n), b, c


def install():
    d.install()
    six.positions = position
    core.allowed = allowed


def overlap(tag,keys):
    name,s,h,p,y,n = unpack(tag)
    if y or s!=h:
        return Q()
    amount=40+40*(s==p)
    def cost(i):
        return sum((Q(v,432*(1000-d5)) for (_,z,l,u,d5,_,_,_),v in keys
                    for x in (i,i+4) if z==0 and x%2**(l-1)==u),Q())
    A,B = cost(s),cost(s+2)
    return amount*A + min((200-amount)*A,amount*B)


def verify(cut,tag,bounds):
    code = prev.code_for(tag)
    assert code[0]!=code[1] and code[4]==0
    cert = json.load(gzip.open(here/(tag+".gz")))
    keys = [(k,v) for k,v in cert if k[0]=="p"]
    req = [d.request(k,code,cut) for k,v in keys]
    jobs = {k:d.price(k) for k in set(req)}
    count,val = core.check(code,cut,None,cert,bounds,jobs)
    weight = sum(v for k,v in keys)
    extra = overlap(tag,keys)*10**15//weight
    print(cut,tag,count,sum(g for z,(k,g) in req),val,extra,val+extra,flush=True)
    first.price.cache_clear()
    assert val+extra>0


if __name__=="__main__":
    assert sys.argv[3] in ("--fast","--signed")
    if "--paired" in sys.argv[4:]:
        from pairedFast import accel
        accel.install(first)
    assert set(tags)=={p.stem for p in here.glob("*.gz")}
    note,update = map(Path,sys.argv[1:3])
    core.tables(note)
    bounds = core.revised(note,update)
    install()
    print("geometry case tests grouped base credit margin")
    for cut,tag in cases:
        verify(cut,tag,bounds)
