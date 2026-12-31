"""Location of 462 when 198, 378 and 396 lie with 42."""
from functools import cache
from pathlib import Path
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from fourOddDV import check as m
from end0BCDV import check as pair
from end240DX import check as left
from right240X import check as right
core,t,cut,six,Q=m.core,m.t,m.cut,m.six,m.Q
request,price,position=pair.request,pair.price,pair.position
cases=right.raw+tuple(tag[:8] for tag in left.cases if tag[-1]!='S')
assert len(cases)==len(set(cases))==688


def code_for(tag):
    a=m.code_for(tag[:4])
    return (*a[:14],*map(int,tag[4:8]),*a[14:])


def allowed(n,a,code,u,c):
    if n in (198,378):return a%6==4
    if n==396:return a%12==4+6*code[17]
    if n==462:return a%6!=4
    return m.allowed(n,a,code,u,c)


@cache
def cell(z,caps,a,b,c,s,omit,large):
    row=pair.cell(z,caps,a,b,c,s,omit,large)
    if not z:return row
    H,W,p,_=pair.m.mark.cell(z,caps,a+8,b,c,0,False,0,(0,None),shorten=False,rectangle=False)
    assert H==row[0]
    return H,W,p,row[3]


def install():
    pair.install()
    six.cell=cell
    core.allowed=allowed


def source(tag):
    separate=tag[0]=="3" and tag[7]=="1" and tag[4]!=tag[6]
    return m.source(tag[:4])+("H" if separate else tag[7])


def weights():
    with gzip.open(here/'weights.gz') as stream:data=json.load(stream)
    assert set(data)=={source(k) for k in cases}
    for k in cases:yield k,data[source(k)]


def compare(tag,cert,bounds):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=='p']
    jobs={r:price(r) for r in {request(k,code,cut) for k,v in keys}}
    total=sum(v for k,v in keys)
    n,val=core.check(code,cut,None,cert,bounds,jobs)
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    credit=saving*10**15//total
    assert n==len(keys) and credit>=0
    return n,val,credit,val+credit


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base credit margin")
    for tag,cert in weights():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
