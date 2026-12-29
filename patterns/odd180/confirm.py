"""Location 550T, shared digit at 270, and a second shortening of 70."""

from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path[:0] = [str(here.parent), str(here.parent / "fine70")]
from replay import core, verifier, virtual, audit as basic_audit
from short import price
from oct240.confirm import Physical, audit, addresses

grid, key = "550T", "1010Y"
prefix = grid + "-" + key + "-ESS-"


@dataclass(frozen=True)
class Branch(Physical):
    region240: int = 0

    def admitted(self, m, r, z):
        if m == 240 and self.octant == -1:
            if self.region240 == 3:
                return z in (3, 5)
            return (z == 1) == (self.region240 == 1)
        return super().admitted(m, r, z)


def partition():
    # 180 outside region 1. Its third is compared with that of 270.
    # 240 is split into octants only if the location of 180 is 011.
    found = Counter()
    for z, h, t, w, r, same in product(
        (0, 3, 5), range(2), range(3), (0, 1, 3, 5), range(8), range(2)
    ):
        bits = "01" if w == 1 else "00"
        path = here.parent / "trials355" / "cross" / (prefix + bits + ".gz")
        if z in (3, 5):
            tag = bits + "-S"
            branch = Branch(-1, 3, -1, -1, int(bits[1]))
        elif h == 0 or t == 0:
            tag = bits + f"-0{h}{min(t,1)}"
            branch = Branch(-1, 0, h, min(t, 1), int(bits[1]))
        elif w in (3, 5):
            tag = "00-011-S"
            branch = Branch(-1, 0, 1, 1, 3)
        else:
            q = r if r < 5 else r - 4
            tag = bits + f"-011-{w}{q}"
            branch = Branch(q, 0, 1, 1, w)
            if w == 0 and q == 3:
                tag += "-G" if same else "-D"
                if same:
                    path = here / (prefix + "G180.gz")
        for m, region, arm in ((180, z, h), (240, w, r)):
            modulus = 12 if m == 180 else 24
            a = next(
                j
                for j in range(modulus)
                if j % (modulus // 3) == (2 * arm + (region >= 3)) % (modulus // 3)
                and j % 3 == region % 3
            )
            assert branch.admitted(m, a, region)
        found[tag, branch, path] += 1
    assert len(found) == 20 and sum(found.values()) == 1152
    assert len({name for name, _, _ in found}) == len(found)
    return sorted(found)


def overlapping():
    # Normalize 10, 30 and 40 to digits 0, 1, 2 and G to 3.
    count = 0
    for a180, a150 in product((0, 1, 2, 4), range(5)):
        assert a180 in (0, 1, 2) or a150 in (0, 1, 2, 3) or a150 == a180
        count += 1
    assert count == 20


def mixed(req, flag, pos, twice):
    z, l, u = pos
    if twice and z == 0 and l > 1 and u % 2:
        assert not flag and len(req[0][0]) == 80
        full = core.compute_price((req, flag))
        shorter = virtual(req, "G270")
        assert full.keys() == shorter.keys()
        return {m: (18 * v + 35 * shorter[m] + 52) // 53 for m, v in full.items()}
    return price(req, flag, "G270", pos)


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    if "--cross" in sys.argv:
        assert "--fast" in sys.argv
    addresses()
    overlapping()
    verifier.start(*map(Path, sys.argv[1:3]))
    widths = set()
    jobs = {}
    total = special = 0
    margins = []
    basic = set()
    alternatives = [
        (name, None, here / (prefix + name + ".gz")) for name in ("H0", "G150")
    ]
    for label, branch, path in alternatives + partition():
        cert = json.load(gzip.open(path))
        prices = {}
        count = weight = 0
        saving = Q()
        for row, v in cert:
            if row[0] != "p":
                continue
            z, l, u = pos = tuple(row[1:4])
            req, flag = core.request(grid, row, key, physical=branch)
            if z < 2:
                n = len(req[0][0])
                assert n == 80 + z
                if branch is None:
                    basic.add((z, l, u, key[:4], req[1], n, True))
                else:
                    widths.add((branch, z, l, u, req[1], n))
            twice = label.endswith("-G")
            job = (
                (req, flag, pos, twice)
                if branch is not None
                else (req, flag, label, pos)
            )
            if job not in jobs:
                jobs[job] = mixed(*job) if branch is not None else price(*job)
            if (req, flag) in prices:
                assert prices[req, flag] == jobs[job]
            prices[req, flag] = jobs[job]
            if label.endswith("-D") and z == 0 and core.inside(1, l, u):
                saving += v * Q(8 * 40, 24 * 81 * (1000 - req[1][0]))
            weight += v
            count += 1
            special += flag
        assert weight > 0
        try:
            margin = core.check(
                grid,
                key,
                cert,
                prices,
                verifier.B,
                keep70=True,
                boost=True,
                parity112="E",
                parity352="S",
                parity448="S",
                physical=branch,
                short_row="H0" if label == "H0" else None,
            )
            assert saving == 0
        except AssertionError as error:
            ((which, gap),) = error.args
            assert which == key and gap < 0 and label.endswith("-D")
            margin = (gap + saving) * 10**15 // weight
        assert margin > 0
        print(label, count, margin, flush=True)
        margins.append(margin)
        total += count
    for row in basic:
        basic_audit(*row)
    for row in widths:
        audit(*row)
    print("tests", total, "double events", special)
    print("widths", len(widths) + len(basic), "minimum", min(margins))
    print("PASS")


if __name__ == "__main__":
    run()
