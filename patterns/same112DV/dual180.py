"""Reevaluate the two B and C certificates after locating 180."""
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
if __package__:
    from . import check as m
else:
    import check as m

here=Path(__file__).resolve().parent
tags=("0BS2","0CS2")


def code_for(tag):
    assert tag in tags
    code=m.code_for(tag)
    # Keep the new physical envelopes separate from those of the first pass.
    return (*code[:-4],"180",*code[-4:])


def position(z,t,j,k,params):
    assert params[-5]=="180" and params[-2] in ("0B","0C")
    a,b,c,s,omit,large=m.position(z,t,j,k,params)
    assert not large and not s
    if not z and not t%2 and not j%3:
        assert a==440 and not omit
        a+=200
    return a,b,c,s,omit,large


def allowed(n,r,code,u,c):
    return m.allowed(n,r,code,u,c) and (n!=180 or r%12==0)


def install():
    source=(here/"supportBC.txt").read_text().splitlines()
    assert source[-1]=="PASS"
    assert [s for s in source[3:-1] if s.startswith("180 ")]==["180 12 0"]
    m.install()
    m.core.allowed=allowed
    m.six.positions=position


def run(bounds):
    certs=dict(m.weights())
    for tag in tags:
        code=code_for(tag)
        cert=certs[tag]
        tests=[(k,v) for k,v in cert if k[0]=="p"]
        jobs={r:m.price(r) for r in {m.request(k,code,m.cut) for k,v in tests}}
        count,val=m.core.check(code,m.cut,None,cert,bounds,jobs)
        assert all(m.t.envelope(z,l,u,(d,e,f),code)[3]==0
                   for (_,z,l,u,d,e,f,order),v in tests)
        print(tag,count,val,flush=True)
        assert count==len(tests) and val>0


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    m.core.tables(note)
    bounds=m.core.revised(note,update)
    install()
    print("case tests margin")
    run(bounds)
