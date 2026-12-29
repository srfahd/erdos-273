"""Independently integrate the union prices at both signed minima."""
from functools import cache
import check
from unionR1L.direct import direct

if not __debug__:
    raise RuntimeError("Enable assertions")


@cache
def price(req):
    z,job,extra=req
    assert (z==0)==(extra is not None)
    return direct((*job,extra))


if __name__=="__main__":
    check.price=price
    print("geometry case tests signed direct")
    for first in (True,False):
        directory=check.t.here if first else check.here
        lines=(directory/"signed.txt").read_text().splitlines()[1:]
        values=[row.split() for row in lines]
        cut,tag,count,margin=min(
            ([check.t.cut]+r if first else r for r in values),
            key=lambda r:int(r[-1]))
        data={} if first else check.source(cut)
        cert=check.certificate(data,tag)
        c,b,n,v=check.verify(cut,tag,cert)
        assert (c,b,n)==(cut,tag,int(count)) and v>0
        print(c,b,n,margin,v,flush=True)
    print("PASS")
