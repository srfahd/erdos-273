"""Replay each comparison with no charge at all for 270."""
from pathlib import Path
import sys
if not __debug__:raise RuntimeError("Enable assertions")
if __package__:
    from . import check as m
else:
    import check as m


def run():
    assert sys.argv[3:]==["--signed"]
    note,update=map(Path,sys.argv[1:3])
    core=m.core
    core.tables(note)
    bounds=core.revised(note,update)
    m.install()
    wanted=(m.here/"signed.txt").read_text().split("m divisor")[0].splitlines()[1:]
    print("case tests margin-without-270")
    for line,(tag,cert) in zip(wanted,m.weights(),strict=True):
        code=m.code_for(tag)
        keys=[(k,v) for k,v in cert if k[0]=="p"]
        req={m.request(k,code,m.cut) for k,v in keys}
        jobs={r:m.price(r)|{270:0} for r in req}
        n,margin=core.check(code,m.cut,None,cert,bounds,jobs)
        case,tests,base,result=line.split()
        assert 270 in core.mixed
        assert tag==case and int(tests)==n and int(result)==margin>0
        print(tag,n,margin,flush=True)
    print("PASS")


if __name__=="__main__":
    run()
