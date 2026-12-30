"""One broad half restriction and the last two positions in a common eighth."""
from pathlib import Path
from functools import cache
import gzip
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from meetDistinctV import check as prev
Q,t,core,cut=prev.Q,prev.t,prev.core,prev.cut
six=prev.six
tags=tuple(letter+step for step in "HXS" for letter in "BC")
oldcell=six.cell


def code_for(tag):
    case,step=tag
    code=prev.code_for(case+('-9-3-180' if step=='H' else '-0-1-180'))
    return (*code[:-2],step,*code[-2:])


def allowed(m,r,code,u,c):
    step=code[-3]
    if m==180:
        return {'H':r%12==6,'X':r%6==5,'S':r%12==0}[step]
    if m==396:return r%12==10
    if step!='H':
        if m==280:return r%8==4
        if m==420:return r%12 in (0,10)
    return prev.allowed(m,r,code,u,c)


def position(z,t,j,k,params):
    a,b,c=prev.position(z,t,j,k,params)
    step=params[-3]
    if not z and step=='S':
        return a+200*(t%2==0 and j%3==0),b,c,int(t%4==2)
    return a,b,c,0


@cache
def cell(z,caps,a,b,c,p):
    if not p:return prev.cell(z,caps,a,b,c)
    assert z==0
    return (*oldcell(z,caps,a,b,c,1,0)[:3],Q())


def install():
    prev.install()
    core.allowed=allowed
    six.positions=position
    six.cell=cell


def weights():
    with gzip.open(here/'weights.gz') as stream:
        data=json.load(stream)
    assert set(data)==set("HXS")
    return {t:data[t[1]] for t in tags}


def overlap(keys):
    values=[Q() for i in range(4)]
    for (_,z,l,u,d,e,f,order),v in keys:
        if z!=0:continue
        for i in range(u,8,2**(l-1)):
            values[i%4]+=Q(v,144*(1000-d))
    return 88*values[1]


def run(tag,bounds,cert):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=='p']
    req={core.request(k,code,cut) for k,v in keys}
    jobs={r:prev.prev.prev.price(r) for r in req}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    saving=overlap(keys)*10**15//sum(v for k,v in keys) if tag[1]=='H' else 0
    print(tag,count,val,saving,val+saving,flush=True)
    assert val+saving>0


if __name__=="__main__":
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    assert sys.argv[3:] in (["--fast"],["--signed"])
    print("case tests base credit margin")
    for tag,cert in weights().items():run(tag,bounds,cert)
