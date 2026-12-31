"""Grouping 70 and 210 on the digit of 60 in orientation 101."""
from pathlib import Path
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from grouped40V import check as m
Q,t,core,cut,six=m.Q,m.t,m.core,m.cut,m.six
price=m.price
tags=tuple(q+c for q in "013" for c in "XBCV")


def code_for(tag):
    return (*m.prev.code_for("101")[:-1],tag,"101")


def allowed(n,r,code,u,c):
    if code[-2][1]=="V":
        if n==270:return True
        if n==250:return r%2==1
    return m.allowed(n,r,code,u,c)


def position(z,t,j,k,params):
    a,b,c,_=m.position(z,t,j,k,params)
    return a,b,c,z==0 and t%2==0


cell=m.cell


def request(k,code,cut):
    _,z,l,u,*rest=k
    job,strip,delta=m.prev.x.request(k,code,cut)
    assert not strip and not delta
    depths=(1,)
    if z==0:
        if l==1:depths=(2,)
        elif u%2==0:
            assert job[2][-1]==70
            depths=()
    return z,depths,job


def install():
    m.install()
    six.positions=position
    six.cell=cell
    core.allowed=allowed
    core.request=request


def compare(tag,cert,bounds):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req={request(k,code,cut) for k,v in keys}
    jobs={r:price(r) for r in req}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    return count,val


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)=={k.replace("C","B") for k in tags}
    return {k:data[k.replace("C","B")] for k in tags}


if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests margin")
    for tag,cert in weights().items():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
