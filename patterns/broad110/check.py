"""Verify every assignment tree on the fixed geometry in domain110."""

from pathlib import Path
import gzip, json, sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from domain110 import shape
from halves339.check import Check, rows, verify
from mode0 import speed


def visit(tree, path, f, b, data):
    if path in tree:
        cert = tree.pop(path)
        v = verify(cert, f, b, data=data, forced=(30, 42, 60))
        assert v > 0, (path, f, b, v)
        yield v, sum(k[0] == "p" for k, _ in cert), sum(k[0] == "W" for k, _ in cert)
        return
    assert len(path) < 5
    if len(path) == 4:
        for t in (0, 1):
            yield from visit(tree, path + str(t), f, {**b, 60: t}, data)
        return
    m = (30, 42, 60, 66)[len(path)]
    options = [0, 1] if all(z == 0 for z in f.values()) else [0, 1, 2]
    if m == 66:
        options.append(5)
    for z in options:
        yield from visit(tree, path + str(z), {**f, m: z}, b, data)


def run():
    speed.patch(rows)
    g = shape.labels(rows)
    U = shape.domain(rows)
    X = Check(U, g)
    B = [Check(rows.Domain([x for x in U if x // 2 % 2 == s], 8, 5), g) for s in (0, 1)]
    shape.original_prices(rows, Check, g, X, B)
    assert X.ms == [6682, 8991, 8991, 0, 0, 1152]
    assert [q.ms[:3] for q in B] == [[3756, 5184, 5184], [2926, 3807, 3807]]
    for side in range(4):
        b28, b40 = divmod(side, 2)
        tree = json.load(gzip.open(here / f"side{side}.json.gz"))
        result = list(visit(tree, "", {}, {28: b28, 40: b40}, (X, *B)))
        assert not tree
        print(
            "halves",
            b28,
            b40,
            "leaves",
            len(result),
            "tests",
            sum(t for v, t, w in result),
            "masks",
            sum(w for v, t, w in result),
            "margin floor at 10^15",
            min(v for v, t, w in result) * 10**15 // 1,
            flush=True,
        )
    print("PASS")


if __name__ == "__main__":
    run()
