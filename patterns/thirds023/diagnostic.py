"""Evaluate the old weights before separating the location of the common third."""
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from even180T import check


def run():
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    check.core.tables(note)
    check.install()
    bounds=check.core.revised(note,update)
    cert=check.base.certificates(check.here,check.tags)
    print("case tests grouped base credit margin")
    for tag in ("312","314"):
        # A and B have identical weights. Without the suffix the verifier
        # takes extrema over all nine representatives, including C.
        assert cert[tag+"A"]==cert[tag+"B"]
        row=check.base.run(tag,cert[tag+"A"],bounds,check.code_for(tag),check.allowed)
        print(*row)
        assert row[-1]<0


if __name__=="__main__":
    run()
