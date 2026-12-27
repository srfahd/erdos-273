"""Price a weighted test combination for case 389."""

from pathlib import Path
import gzip, json, sys

update = (
    Path(sys.argv.pop(2)).resolve()
    if len(sys.argv) > 2 and sys.argv[2] != "--fast"
    else None
)

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from case375 import check as core
from choice389 import prices
from case375.check import Check, Pair, Verify, rows, g, rem, Z


def free(a, b):
    head = {4: 0, 6: 1, 12: 2, 16: 2, 18: 0, 36: a, 72: b}
    U = [u for u in range(144) if all(u % m != r for m, r in head.items())]
    assert sum(5 - u % 2 for u in U) in (242, 244, 247)

    def relabel(u):
        v = (u + 1) % 144
        if v % 2 and v % 3 != 2:
            v = (v + 64 * (1 - 2 * (v % 3))) % 144
        return v

    assert len(set(map(relabel, range(144)))) == 144
    return rows.Domain(sorted(map(relabel, U)), 4, 2)


class Replay(Verify):
    def __init__(self, a, b):
        U = free(a, b)
        self.X = Check(U, g)
        assert self.X.ms[2] == self.X.ms[4] == 0
        if b % 2 == 0:
            assert self.X.tags[0] == self.X.tags[1]
        self.pair = {p: Pair(U, g, p) for p in (5, 7, 11)}
        self.l = sorted(self.pair[5].labels)
        self.zms = list(rem)
        self.obs = self.l + list(self.X.V) + self.zms
        self.m3 = [m % 3 == 0 if type(m) == int else bool(m[0]) for m in self.obs]
        # Request individual maxima on the actual domain. No removed label
        # and no extra upper bound from any of the case 375 splits.
        self.code = "0"
        self.cap = None

    def test(self, cert, fixed):
        tests, shapes = [], []
        for (tag, *args), v in cert:
            assert type(v) == int
            if tag == "p":
                z, s, i, j, k, p, t, order = args
                assert (
                    s == 2
                    and all(type(m) == int for m in order)
                    and sorted(order) == self.l
                    and v > 0
                )
                ids = {m: u for u, m in enumerate(self.l)}
                tests.append(([z, i, j, k, p, t, [ids[m] for m in order]], v))
            elif tag == "H":
                z, d = args
                assert z in Z and 0 <= d < len(self.X.forms) and v >= 0
                shapes.append((z, d, v))
            else:
                raise ValueError(f"Unknown record {tag}")
        margin = self.check(fixed, (tests, shapes, []))
        assert margin > 0
        return len(tests), len(shapes), margin * 10**15 // 1


# The first five pairs use the original Note 25 rates alone.
original = [(6, 10), (6, 66), (10, 34), (10, 6), (10, 3)]
extended = [(6, 3), (6, 22), (6, 30)]


def run():
    forest = json.load(gzip.open(here / "cert.json.gz"))
    assert sorted(forest) == sorted(f"{a}-{b}" for a, b in original + extended)
    for a, b in original + extended:
        if (a, b) == extended[0]:
            if update is None:
                print(
                    "PASS for five pairs only. Supply the update directory for all eight."
                )
                return
            core.K, core.E = prices.table(update, core)
        r = Replay(a, b)
        branches = forest[f"{a}-{b}"]
        need = ["0", "1", "3", "5"] if b % 2 else ["0", "3", "5"]
        if (a, b) == (10, 3):
            need = ["all"]
        assert sorted(branches) == need
        result = []
        for key in need:
            fixed = {10: 0, 28: 3, 40: 3}
            if key != "all":
                fixed[30] = int(key)
            result.append(r.test(branches[key], fixed))
        print(
            "pair",
            a,
            b,
            "leaves",
            len(result),
            "tests",
            sum(x for x, y, v in result),
            "shapes",
            sum(y for x, y, v in result),
            "margin floor at 10^15",
            min(v for x, y, v in result),
            flush=True,
        )
    print("PASS")


if __name__ == "__main__":
    run()
