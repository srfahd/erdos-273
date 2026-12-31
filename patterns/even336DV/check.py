"""The remaining placements at 336 with 88 in quarter 0 or 1."""
from pathlib import Path
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from all296DV import check as m
core,cut,t=m.core,m.cut,m.t
code_for,request,price=m.code_for,m.request,m.price
position,cell,allowed=m.position,m.cell,m.allowed
install,compare=m.install,m.compare
types=m.types
cases=tuple(k for k in m.m.cases if k[0] in '01' and k[3]=='0')
assert len(cases)==len(set(cases))==344


def source(tag):
    root=m.m.m.source(tag[:4])+tag[7]
    return root+('U' if tag[7]=='1' and tag[4]!=tag[6] and tag[:2] in ('0D','0F','1B','1C') else '')


def weights():
    with gzip.open(here/'weights.gz') as stream:data=json.load(stream)
    assert len(data)==10 and set(data)=={source(k) for k in cases}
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
