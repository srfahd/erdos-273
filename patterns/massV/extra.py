"""An alternative to splitting cases. Keep the two regions of 150 together."""
from pathlib import Path
import gzip
import json
import sys
if __package__:
    from . import limits
else:
    import limits
check=limits.check
core=check.core
if not __debug__:
    raise RuntimeError("Enable assertions")


def extras():
    with gzip.open(check.here/"weights.gz") as f:
        orders,weights=json.load(f)
    assert len(weights)==6
    for cert in weights.values():
        for key,w in cert:
            if key[0]=="p":
                assert type(key[-1]) is int and 0<=key[-1]<len(orders)
                key[-1]=orders[key[-1]]
    return weights


def run(bounds,mode):
    certs=extras()
    data=limits.read(mode)
    cases=sorted(set((c,t) for c,t,_ in limits.residual(data)))
    assert set(certs)=={c+"-"+t for c,t in cases}
    total=0
    print("geometry case tests base sum-nine margin")
    for cut,tag in cases:
        cert=certs[cut+"-"+tag]
        tests,base,gains=check.verify(cut,tag,cert,bounds)
        fee=dict(zip(check.free,gains,strict=True))
        subtotal=sum(sorted(fee[m] for m in check.special)[:9])
        print(cut,tag,tests,base,subtotal,base+subtotal,flush=True)
        assert base+subtotal>0
        total+=tests
    print("tests",total)
    print("PASS")


if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    run(core.revised(note,update),sys.argv[3][2:])
