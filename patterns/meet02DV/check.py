"""The thirds at 198 and 396 coincide when both 88 and 112 are on the same half and different quarters."""
from pathlib import Path
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from all296DV import check as prev
m,core,t,cut,types=prev.m,prev.core,prev.t,prev.cut,prev.types
request,price,position,cell,code_for=prev.request,prev.price,prev.position,prev.cell,prev.code_for
cases=tuple(tag for tag in m.cases if tag[0]+tag[3]=="02" and tag[4]!=tag[6])


def source(tag):
    if tag=="0DL21000":return tag
    return m.m.source(tag[:4])+tag[7]


def allowed(n,a,code,u,c):
    if n==336:return a%12==4
    if n==400:return a%2==0
    return prev.allowed(n,a,code,u,c)


def install():
    prev.install()
    core.allowed=allowed


def compare(tag,cert,bounds):
    return prev.compare(tag,cert,bounds,allowed)


def weights():
    with gzip.open(here/'weights.gz') as stream:data=json.load(stream)
    assert len(cases)==108 and len(data)==5 and set(data)=={source(k) for k in cases}
    for k in cases:yield k,data[source(k)]


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base credit positive gains margin")
    for tag,cert in weights():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
