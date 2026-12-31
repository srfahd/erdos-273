"""Excluding 420 in the progression of 42 for D and F in quarter three."""
from pathlib import Path
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from cross3Q import check as m


def suffixes(d,w):
    yield '99391U'
    for i in ('024' if w=='1' else '9'):
        yield '9'+i+'393K'
    for i in '024':
        for f in ('0123467' if w=='1' and i=='4' else '9'):
            yield '9'+i+'3'+f+'7K'
    for e in '024':yield '9939'+e+'F'
    if w=='1' and d=='D':
        yield '99390S'
        for i in '024':
            for e in ('246' if i=='2' else '24'):
                yield '9'+i+'39'+e+'S'
    else:
        for e in '024':yield '9939'+e+'S'
    if d=='D':
        yield '99399A'
        yield '99390D'
        yield '99392D'
        for i in ('024' if w=='1' else '9'):
            yield '9'+i+'394D'
    else:
        for v in 'EGT':
            for e in '024':yield '9939'+e+v


cases=tuple('3'+d+'L01011'+s+w for w in '12' for d in 'DF' for s in suffixes(d,w))
assert len(cases)==len(set(cases))==93


def source(tag):
    p,i,r,f,e,d,w=tag[8:]
    if d in 'EGT':d='D'
    if d=='K':f='9'
    return p+i+r+f+e+d+w


def weights():
    with gzip.open(here/'weights.gz') as stream:data=json.load(stream)
    assert set(data)=={source(k) for k in cases}
    for tag in cases:yield tag,data[source(tag)]


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    m.core.tables(note)
    bounds=m.core.revised(note,update)
    m.install()
    if sys.argv[3]=="--fast":
        from spot240.four import accelerate
        m.core.task=accelerate
    print("case tests base credit increments margin")
    for tag,cert in weights():
        result=m.compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
