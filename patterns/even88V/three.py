"""Place 352 in quarter 3 once the two-digit test puts 88 there."""
from pathlib import Path
from math import gcd
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
core=check.core
t=check.t


def code_for():
    code=t.prev.code_for("L30")
    return 1,0,*code[2:-1],98,(9,None,None),code[-1]


def allowed(m,r,code,u,c):
    if m==352:return r%8!=6
    return check.allowed(m,r,code,u,c)


def main():
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    check.install()
    core.allowed=allowed
    code=code_for()
    from quarterDistinctV import audit
    locations=audit.directions(code)
    for m in set(core.mixed)|set(core.domain(t.cut)[0][1]):
        g=gcd(m,144)
        actual={r for r in range(g) if allowed(m,r,code,None,t.cut)}
        if m==352:assert actual==set(range(16))-{6,14}
        else:assert actual=={r for r in range(g) if t.prev.allowed(m,r,code,None,t.cut)}
    for z in range(2):
        for q in range(16):
            for j in range(9):
                a,b,c=audit.counts(z,q,j,code[-1])
                s=200*int(not z and not j and q%4==1)
                assert check.position(z,q,j,0,code[14:])==(a-s,b,c,s,5*(q%2==0))
    with gzip.open(check.here/"three.gz") as stream:cert=json.load(stream)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req={check.request(k,code,t.cut) for k,v in keys}
    jobs={r:check.f.price(r) for r in req}
    count,val=core.check(code,t.cut,None,cert,bounds,jobs)
    credit=sum(v*t.t.envelope(z,l,u,(d,e,g),code)[3]
               for (_,z,l,u,d,e,g,order),v in keys)
    add=credit*10**15//sum(v for k,v in keys)
    print("projections",locations,"cells",2*16*9)
    print("tests base credit margin")
    print(count,val,add,val+add)
    assert val+add>0


if __name__=="__main__":
    main()
