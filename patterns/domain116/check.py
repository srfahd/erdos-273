"""Verify all selected binary and ternary assignments on domain116."""

from pathlib import Path
import gzip, json, sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from domain116 import shape
from halves339.check import Check, rows, verify
from mode0 import speed


def visit(path, side, data):
    digits = "".join(map(str, path))
    fn = here / f"t{side}_{digits}.json.gz"
    if fn.is_file():
        f = dict(zip((30, 42, 60, 66), path))
        b = {28: side // 2, 40: side % 2}
        if len(path) == 5:
            b[60] = path[4]
        cert = json.load(gzip.open(fn))
        v = verify(cert, f, b, data=data, forced=(30, 42, 60))
        assert v > 0, (path, side, v)
        yield v, sum(k[0] == "p" for k, t in cert), sum(k[0] == "W" for k, t in cert)
        return
    assert len(path) < 5, fn
    if len(path) == 4:
        options = (0, 1)
    else:
        options = (0, 1, 2) if 1 in path else (0, 1)
        if len(path) == 3:
            options += (5,)
    for z in options:
        yield from visit(path + (z,), side, data)


def run():
    speed.patch(rows)
    g = shape.labels(rows)
    U = shape.domain(rows)
    X = Check(U, g)
    B = [Check(rows.Domain([x for x in U if x // 2 % 2 == s], 8, 5), g) for s in (0, 1)]
    shape.original_prices(rows, Check, g, X, B)
    assert X.ms == [6682, 8991, 8991, 0, 0, 1152]
    assert [q.ms[:3] for q in B] == [[4620, 5184, 5184], [2062, 3807, 3807]]
    for side in range(4):
        stats = list(visit((), side, (X, *B)))
        print(
            "Halves",
            side // 2,
            side % 2,
            "leaves",
            len(stats),
            "tests",
            sum(b for a, b, c in stats),
            "masks",
            sum(c for a, b, c in stats),
            "margin floor at 10^15",
            min(a for a, b, c in stats) * 10**15 // 1,
            flush=True,
        )
    print("PASS")


if __name__ == "__main__":
    run()
