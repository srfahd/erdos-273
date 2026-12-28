"""Verify the additional column partitions for 0131100."""

from collections import defaultdict
from itertools import product
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from rows103.check import Replay, Grid, key, live


def choose(x, y, z, a, b, c):
    k = key(x, y, z)
    if k not in ("333", "555"):
        return k
    if a < 2:
        return k + "L"
    if a == x:
        return k + "E"
    if b != a:
        return k + "O"
    return k + ("D" if c == 0 else "T")


def grid(name):
    if name == "LSX":
        return Replay(10, 6)
    if len(name) <= 3:
        return Grid(name)
    x = int(name[0])
    t = 8 - x
    columns = {
        "L": {},
        "E": {96: x},
        "O": {96: t},
        "D": {96: t, 192: t},
        "T": {96: t, 192: t, 256: 3},
    }
    return Grid(name[:3], columns[name[-1]])


def fixed(name, case):
    x, y, z, a, b, c = case
    if name == "LSX":
        return ((108, x), (162, y))
    if name.endswith("S"):
        return ((486, z),)
    if len(name) <= 3:
        return ()
    return {"L": ((96, a),), "E": (), "O": ((192, b),), "D": ((256, c),), "T": ()}[
        name[-1]
    ]


def verify():
    bykey = defaultdict(list)
    for case in product(live, live, live, live, live, (0, 3)):
        bykey[choose(*case)].append(case)
    assert sum(map(len, bykey.values())) == 2048 and len(bykey) == 25
    assert set(bykey) == {p.stem for p in here.glob("*.gz")}
    print("leaf tuples checks tests H floor")
    total = checks = 0
    margins = []
    for name in sorted(bykey):
        R = grid(name)
        cert = json.load(gzip.open(here / (name + ".gz")))
        assert all(k[0] == "H" or k[-3:-1] == [5, 0] for k, v in cert)
        fixes = {fixed(name, case) for case in bykey[name]}
        L = []
        for fix in sorted(fixes):
            f = {
                10: 0,
                28: 0,
                40: 0,
                30: 0,
                42: 1,
                22: 3,
                60: 1,
                66: 1,
                70: 0,
                88: 0,
                **dict(fix),
            }
            assert f.keys() <= set(R.obs)
            n, h, v = R.test(cert, f)
            assert v > 0
            L.append(v)
        total += n
        checks += len(L)
        margins.extend(L)
        print(name, len(bykey[name]), len(L), n, h, min(L), flush=True)
    print("tests", total, "checks", checks, "minimum", min(margins))
    print("PASS")


if __name__ == "__main__":
    verify()
