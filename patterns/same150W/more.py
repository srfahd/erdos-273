"""Place 396 and 462 in the progression of 42 after the six placements."""
from pathlib import Path
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
if __package__:
    from . import check as m
else:
    import check as m
code_for=m.code_for
Q,t,core,cut,six=m.Q,m.t,m.core,m.cut,m.six
price,request,position,cell=m.price,m.request,m.position,m.cell
here=Path(__file__).resolve().parent
tags=tuple(q+h+str(n)+"_"+j for q in "013" for h in "XV"
           for n in (396,462) for j in "01")


def allowed(n,r,code,u,c):
    if n==198:return r%6==4
    if n==int(code[-2][2:5]):return r%6!=4
    return m.allowed(n,r,code,u,c)


def install():
    m.install()
    core.allowed=allowed


def weights():
    with gzip.open(here/'more.gz') as stream:data=json.load(stream)
    assert set(data)=={k.split("_")[0] for k in tags}
    return {k:data[k.split("_")[0]] for k in tags}


if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base credit margin")
    for tag,cert in weights().items():
        result=m.compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
