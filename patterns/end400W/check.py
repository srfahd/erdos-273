"""Remaining comparisons for the quarter of 400 under a common digit at 70 and 150."""
from pathlib import Path
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from lift400W import check as base
core,cut,Q,t=base.core,base.cut,base.Q,base.t
code_for,allowed,position,cell=base.code_for,base.allowed,base.position,base.cell
request,price,install=base.request,base.price,base.install
rates,labels,charges=base.rates,base.labels,base.charges
compare=base.compare
tags=("i039","i079")+tuple("i"+i+e+f for i in "24" for e in "37" for f in "37")


def source(tag):
    return {"i237":"i233","i473":"i437"}.get(tag,tag)


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)==set(map(source,tags))
    return {tag:data[source(tag)] for tag in tags}


if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base credit",*labels,"margin")
    for tag,cert in weights().items():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
