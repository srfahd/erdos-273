"""Insert the third of 180 at the six tags with 88 in quarter zero and 270 in B, C or F."""
import gzip
import json
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from batchSmallDV import export as base
m=base.m
tags=tuple('0'+a+'S'+b for a in 'BCF' for b in '02')


def code_for(tag,u):
    assert tag in tags and u in (0,1)
    head=m.code_for(tag)
    assert head[14:]==(int(tag[-1]),'small',tag[:2],'111')
    return (*head[:14],u,*head[14:])


def allowed(n,a,code,v,cut):
    if not base.allowed(n,a,code,v,cut):return False
    if n==180:return a%12==0
    if n in (198,462):return a%6==4
    return True


def position(z,t,j,k,params):
    u=params[0]
    a,b,c,s,omit,large=m.position(z,t,j,k,params[1:])
    if not z and not t%2 and j%3==u:
        assert (a,s)==((600,40) if not j and params[-2]=='0F' else (440,0))
        assert not omit and not large
        a+=200
    return a,b,c,s,omit,large


def install():
    m.install()
    m.core.allowed=allowed
    m.six.positions=position


def weights():
    with gzip.open(here/'weights.gz') as stream:data=json.load(stream)
    assert set(data)=={t.replace("C","B") for t in tags}
    for tag in tags:
        for u in ((0,1) if tag[1]=="F" else (0,)):
            yield tag,u,data[tag.replace("C","B")]


def run(tag,u,cert,bounds):
    code=code_for(tag,u)
    tests=[(k,v) for k,v in cert if k[0]=='p']
    jobs={r:m.price(r) for r in {m.request(k,code,m.cut) for k,v in tests}}
    n,val=m.core.check(code,m.cut,None,cert,bounds,jobs)
    assert n==len(tests)
    amount=sum(v*m.t.envelope(z,l,h,(d,e,f),code)[3]
               for (_,z,l,h,d,e,f,order),v in tests)
    credit=amount*10**15//sum(v for k,v in tests)
    print(tag,u,n,val,credit,val+credit,flush=True)
    assert val+credit>0


if __name__=='__main__':
    assert sys.argv[3:] in (['--signed'],['--fast'])
    note,update=map(Path,sys.argv[1:3])
    m.core.tables(note)
    bounds=m.core.revised(note,update)
    install()
    print('case third180 tests base singleton margin')
    for tag,u,cert in weights():run(tag,u,cert,bounds)
