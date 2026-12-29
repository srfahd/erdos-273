"""Use the same CRT and credit controls on the 553T diagrams and weights."""

if __package__:
    from . import check
else:
    import check
from finish101 import audit as base

if not __debug__:
    raise RuntimeError("Enable assertions")


if __name__=="__main__":
    assert check.cut=="553T"
    assert check.local=={p.stem for p in check.here.glob("*.gz")}
    base.check=check
    base.run()
