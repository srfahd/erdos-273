"""The half of 88 if 270 uses the digit of 40 or 60 in R0."""
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from meetDistinctV import check as t
from finishDistinctV import check as f
core=t.core
tags=("002","042","0X9","0A0","0A4","200","202","204","206","2X9")


def code_for(tag):
    a,s,i=tag
    code=t.prev.code_for("L0"+a)
    # Disable the pooled 88 overlap correction. Pay only the known duplicate.
    slot={"X":98,"A":99,"0":0,"4":4}[s]
    return 1,0,*code[2:-1],slot,(int(i),None,None),code[-1]


def allowed(m,r,code,u,c):
    s=code[-3]
    if m==352:
        if s==98:return r%8!=0
        if s!=99:return r%16==2*s
    return t.allowed(m,r,code,u,c)


def position(z,q,j,k,params):
    a,b,c=t.position(z,q,j,k,params)
    c+=int(q==params[-3])
    debit=200*int(z==j==0 and q%4==1)
    return a-debit,b,c,debit,5*(q%2==0)


def cell(z,caps,a,b,c,debit,lifts):
    if not z:return f.cell(z,caps,a,b,c,debit,lifts)
    assert not debit
    return t.cell(z,caps,a,b,c)


def request(k,code,cut):
    _,z,l,u,*_=k
    assert z or l>=2
    omit=z==0 and u%2==1
    if omit:assert k[-1][-1]==70
    return omit,t.prev.prev.request(k,code,cut)


def install():
    t.install()
    t.six.positions=position
    t.six.cell=cell
    core.allowed=allowed
    core.request=request


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)==set(tags)
    return data


def run(tag,bounds,cert):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req={request(k,code,t.cut) for k,v in keys}
    jobs={r:f.price(r) for r in req}
    count,val=core.check(code,t.cut,None,cert,bounds,jobs)
    credit=sum(v*t.t.envelope(z,l,u,(d,e,g),code)[3]
               for (_,z,l,u,d,e,g,order),v in keys)
    add=credit*10**15//sum(v for k,v in keys)
    print(tag,count,val,add,val+add,flush=True)
    assert val+add>0


if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base credit margin")
    for tag,cert in weights().items():run(tag,bounds,cert)
