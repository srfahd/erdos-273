"""Binary half tests for the (0, 11) signature of configuration 339."""

from pathlib import Path
import sys, gzip, json

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from halves339 import check as prev
from halves339.check import Check, Pair, low, rows, rem, tags

g = rows.enumerate_labels()
for m in (36, 72):
    del g[0][0][m]

n = 144


def domain(a, b):
    head = {4: 1, 6: 1, 12: 3, 16: 2, 18: 5, 36: a, 72: b}
    U = rows.Domain(
        [u for u in range(n) if all(u % m != v for m, v in head.items())], 4, 2
    )
    return [
        Check(A, g)
        for A in [U]
        + [rows.Domain([u for u in U if u // 2 % 2 == s], 4, 2) for s in (0, 1)]
    ]


data = domain(0, 11)
X, *halves = data
assert X.ms == [17, 21, 21, 0, 0, 6]


def check_domains():
    ref = tags(data)
    assert ref[1] == ref[2]
    count = 0
    for a in range(0, 36, 4):
        for b in (11, 35, 47, 71):
            t = tags(domain(a, b))
            assert sorted(t[:3]) == sorted(ref[:3])
            assert t[3:] == ref[3:]
            count += 1
    assert count == 36
    print("Matching domains", count)


def test(*args):
    return prev.test(*args, data=data)


def verify(cert, region, binary):
    return prev.verify(cert, region, binary, data=data, forced=(30, 42, 60))


def visit(node, region, binary):
    if len(node) == 2 and type(node[0]) == int:
        m, kids = node
        assert m in (30, 42, 60, 66, 96) and m not in region
        options = [0, 1, 2]
        if not {1, 2}.intersection(region.values()):
            options.remove(2)
        if m in (66, 96):
            options.append(5)
        assert sorted(kids) == list(map(str, options))
        for z in options:
            yield from visit(kids[str(z)], {**region, m: z}, binary)
        return
    assert type(node) == list
    margin = verify(node, region, binary)
    assert margin > 0, (region, binary, margin)
    yield margin, sum(k[0] == "p" for k, v in node), sum(k[0] == "W" for k, v in node)


def run():
    check_domains()
    trees = json.load(gzip.open(here / "cert.json.gz", "rt"))
    assert len(trees) == 4
    for side, tree in enumerate(trees):
        h, k = divmod(side, 2)
        results = list(visit(tree, {}, {28: h, 40: k, 60: 0}))
        print(
            "Halves at 28 and 40",
            h,
            k,
            "leaves",
            len(results),
            "tests",
            sum(b for a, b, c in results),
            "masks",
            sum(c for a, b, c in results),
            "margin floor at 10^15",
            int(min(a for a, b, c in results) * 10**15),
            flush=True,
        )
    print("PASS")


if __name__ == "__main__":
    run()
