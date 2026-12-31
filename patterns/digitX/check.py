"""Two digits for 240 and for 180 in R0, and a restriction on equality."""
from functools import cache
from pathlib import Path
import sys
import gzip
import json
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from loc240X import check as prev
from small280V import check as base
from grouped40V import check as gr
Q=base.Q
core,cut,t,source=prev.core,prev.cut,prev.t,prev.source
request,price=prev.request,prev.price
cases=tuple(k+suffix for k in prev.cases for suffix in
            (["9P"]*(k[5]=="D")+[e+"F" for e in "023467"]+
             [e+"S" for e in "0246" if k[5]=="D"]))


def code_for(tag):
    assert tag in cases
    code=prev.code_for(tag[:6]+"0")
    return (*code[:20],int(tag[6]),tag[7],*code[21:])


def allowed(n,a,code,v,c):
    if n==240:
        return a%6==0 and a%24 in (0,6,12) and (code[20]==9 or a%16==2*code[20])
    return prev.allowed(n,a,code,v,c)


def position(z,t,j,k,params):
    a,b,c,omit=prev.prev.position(z,t,j,k,(*params[:6],*params[8:]))
    e,kind=params[6:8]
    inside=not z and params[4]=="D" and t%2==0 and j%3==0
    s=40 if kind=="P" and inside else 0
    if not z and t%8==e:
        a+=200
        if kind=="F":s=40+40*(t%2)
        if kind=="S" and inside:s=200
    return a-s,b,c,omit,s


@cache
def cell(z,caps,a,b,c,omit,s=0):
    if not s:return prev.cell(z,caps,a,b,c,omit)
    assert not z and a in (600,640,800)
    if a<800 or omit:return base.cell(z,caps,a,b,c,s,omit,True)
    assert s==40 and b<=2 and c<=2 and caps[0]<800
    H,high,pure,_=gr.cell(z,caps,800,b,c,False)
    return H,high,pure*Q(192,200),Q(s,1000-caps[0])


def install():
    prev.install()
    if "--fast" in sys.argv:
        from spot240 import four
        core.task=four.accelerate
    prev.prev.prev.m.six.positions=position
    prev.prev.prev.m.six.cell=cell
    core.allowed=allowed


def weights():
    with gzip.open(here/"weights.gz") as stream:selection,data=json.load(stream)
    assert set(data)==set(selection.values())
    assert set(selection)==set(cases)
    for k in cases:yield k,data[selection[k]]



def compare(tag,cert,bounds):
    code=code_for(tag)
    tests=[(key,v) for key,v in cert if key[0]=="p"]
    req=[request(key,code,cut) for key,v in tests]
    jobs={r:price(r) for r in set(req)}
    n,val=core.check(code,cut,None,cert,bounds,jobs)
    assert n==len(tests)
    weight=sum(v for _,v in tests)
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in tests)
    credit=saving*10**15//weight
    assert credit>=0
    return n,val,credit,val+credit


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base intersection margin")
    for tag,cert in weights():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
