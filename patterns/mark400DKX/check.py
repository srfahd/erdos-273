"""Use the eighth of 400 in both large progressions on the half of 28."""
from pathlib import Path
import sys
import gzip
import json
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from batchDKX import export as prior
from grouped40V import check as group
m,core,t,cut=prior.m,prior.core,prior.t,prior.cut
price,request,factors=prior.price,prior.request,prior.factors

table=(prior.here/"support.txt").read_text().splitlines()
assert table[0]=="comparisons 62 unmarked 516 compulsory 65" and table[-1]=="PASS"
orig=tuple(table[1].split()[1:])
assert len(set(orig))==len(orig)==14
support={}
for line in table[3:-1]:
    n,d,*r=map(int,line.split())
    assert n not in support and n%d==48%d==0
    support[n]=(d,set(r))
assert len(support)==65
support[540]=(12,{0,11})
cases=tuple(tag+str(e) for tag in orig for e in range(8)
            if tag in ("0XL2004","0XL2040") or tag[:6]=="3XL013" or
            (tag[0]=="0" and e%2==0))


def code_for(tag):
    assert tag[:7] in orig and tag[7] in "01234567"
    a=prior.code_for(tag[:7])
    return (*a[:24],int(tag[7]),*a[24:])


def position(z,t,j,k,params):
    a,b,c,omit=prior.position(z,t,j,k,(*params[:10],*params[11:]))
    if t%8==params[10] and (z or not t%2):a+=40
    return a,b,c,omit


def allowed(n,a,code,v,c):
    if n==400:return a%16==2*code[24]
    if n in support:
        d,S=support[n]
        if a%d not in S:return False
    return prior.allowed(n,a,code,v,c)


def cell(z,caps,a,b,c,omit):
    if z or omit or a not in (480,680):return prior.cell(z,caps,a,b,c,omit)
    return group.cell(z,caps,a+8,b,c,omit)


def install():
    prior.install()
    m.dg.prev.prev.prev.m.six.positions=position
    m.dg.prev.prev.prev.m.six.cell=cell
    core.allowed=allowed


def weights():
    with gzip.open(prior.here/"weights.gz") as stream:data=json.load(stream)
    assert len(cases)==64
    for tag in cases:yield tag,data[tag[:7]]


def compare(tag,cert,bounds):
    code=code_for(tag)
    tests=[(key,v) for key,v in cert if key[0]=="p"]
    jobs={r:price(r) for r in {request(k,code,cut) for k,v in tests}}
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
