"""Situate 240, 336 and 400 for 270 in the progression of 42 and 420 with 30."""
from pathlib import Path
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from cross3C.check import compare,core,install,raw

suffixes=(
    '99399G0','99399T0',
    *('9939'+e+d+'0' for e in '024' for d in 'FSE'),
    '99391U0','99393P0','99397P0',
    '90393K0','92393K0',
    *('993'+f+'3K0' for f in '024'),
    *('943'+f+'3K0' for f in '137'),
    '90397K0',
    *('993'+f+'7K0' for f in '02'),
    *('9'+i+'3'+f+'7K0' for i in '24' for f in '347'),
)
cases=tuple(raw[0]+s for s in suffixes)
assert len(cases)==len(set(cases))==31


def source(tag):
    if tag[-2]=='T':return tag[:-2]+'G0'
    if tag[-2]=='P':return tag[:-3]+'3P0'
    return tag


def weights():
    with gzip.open(here/'weights.gz') as stream:index,lists=json.load(stream)
    assert set(index)=={source(k) for k in cases}
    assert set(index.values())==set(range(len(lists)))
    for tag in cases:yield tag,lists[index[source(tag)]]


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
