"""Disjoint thirds of 198 and 396 with 88 in quarter 3."""
from pathlib import Path
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from tripleDV import check as prev
from all296DV.check import gains
core,t,cut,six,Q,m=prev.core,prev.t,prev.cut,prev.six,prev.Q,prev.m
cell=prev.pair.cell
raw=tuple(tag for tag in prev.cases if tag[0]=='3' and tag[4]!=tag[6])


def split(tag):
    y,u,e,h=map(int,tag[4:8])
    if not h or u%3:return ('999',)
    if not y*e:return ('099','299','499')
    last=('413','418') if tag=='3DL01021' else ('419',)
    return ('909','929','949','099','219','239','439')+last


cases=tuple(tag+s for tag in raw for s in split(tag))
assert len(raw)==108 and len(cases)==len(set(cases))==175


def source(tag):
    y,u,e,h,i,r,s=map(int,tag[4:])
    d=m.source(tag[1])
    if not h:return d+'H'
    if u%3:return d+('P' if e and y else 'U')
    if not y*e:return d+str(i)+('A' if y or not i else 'B')
    if s!=9:return 'S'+str(s)
    return d+str(i)+str(r)


def weights():
    with gzip.open(here/'weights.gz') as stream:data=json.load(stream)
    assert set(data)=={source(k) for k in cases}
    for k in cases:yield k,data[source(k)]


def code_for(tag):
    a=prev.code_for(tag[:8])
    return (*a[:18],*map(int,tag[8:]),*a[18:])


def position(z,t,j,k,params):
    i,r,s=params[4:7]
    a,b,c,d,omit,large=prev.position(z,t,j,k,(*params[:4],*params[7:]))
    if z and t%8==r and a+8<=608:a+=40
    if z and t%8==i:b=min(5,b+1)
    if s==3 and t==s:c+=1
    return a,b,c,d,omit,large


def allowed(n,a,code,u,c):
    i,r,s=code[18:21]
    if n==462:return a%6==4
    if n==280:return a%4==0
    if n==336:return a%12==4 and (i==9 or a%16==2*i)
    if n==400:return a%2==0 and (r==9 or a%16==2*r)
    if n==352 and s!=9:return a%8!=6 if s==8 else a%16==2*s
    return prev.allowed(n,a,(*code[:18],*code[21:]),u,c)


request,price=prev.request,prev.price


def install():
    prev.pair.install()
    six.positions=position
    core.allowed=allowed
    core.request=request


def omitted(tag):
    return (336,)*(tag[8]!='9')+(352,)*(tag[10]=='3')


def compare(tag,cert,bounds):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=='p']
    jobs={r:price(r) for r in {request(k,code,cut) for k,v in keys}}
    total=sum(v for k,v in keys)
    delta=[]
    def report(prices,w,g):
        assert w==total
        delta.extend(gains(keys,code,prices,w,allowed,position,omit=omitted(tag)))
    n,val=core.check(code,cut,None,cert,bounds,jobs,report=report)
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    credit=saving*10**15//total
    assert n==len(keys) and credit>=0 and len(delta)==296
    return n,val,credit,sum(delta),val+credit+sum(delta)

if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base credit increments margin")
    for tag,cert in weights():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
