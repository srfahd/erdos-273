"""One word per process so all cached tables refer to the same set of labels."""
from fractions import Fraction as Q
import gzip
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from more198Z import check as core
from row270 import sieve

word = sys.argv[3]
assert word in ("0100100", "0101100")
s = int(word[3])
old = 100 if s else 150
new = 2 * old
assert new not in core.mixed and old in core.mixed
assert core.mixed is sieve.mixed
a, b, d, e, f = core.mixed.pop(old)
assert old == 2**a * 3**b * 5**d and e == f == 0
core.mixed[new] = (a + 1, b, d, e, f)


def widths(z, q, j, code):
    w = (
        208 + 200 * (z == 0)
        + 40 * (z == 0 and (s == 1 or q % 2 == 0))
        + 40 * (q % 2 == 1 and (s == 0 or q % 4 == 3))
        + 200 * (q % 4 == 1)
        + 200 * (z == s and q % 2 == 1)
        + 200 * (z == 0 and j == 0)
    )
    v = (z == 1) + (q % 2 == 0) + (z == 1 and j % 3 == 0)
    return Q(w, 1000), Q(v, 7), Q(1 + (z == 1), 11)


def allowed(m, r, code, at112, cut):
    q = r // 2
    z = r % 3 + 3 * (r % 2)
    if m in (10, 22, 28, 40, 70, 88, 100, 112, 200, 250) and r % 2:
        return False
    if m == 28:
        return q % 2 == 0
    if m == 40:
        return q % 4 == 1
    if m == 60:
        return z == s and q % 2 == 1
    if m == 100:
        return q % 2 == 1
    if m == 200:
        return q % 4 == 3
    if m == 300:
        return z == 0 and q % 2 == 0
    if m in (30, 150, 270):
        return z == 0
    if m in (42, 66, 126, 198, 210, 330):
        return z == 1
    if m == 112:
        return q % 4 == at112
    return True


def excess(cert):
    if s:
        return 0
    total, saving = 0, Q()
    assert widths(0, 1, 0, None)[0] == widths(0, 5, 0, None)[0] == Q(1048, 1000)
    for k, v in cert:
        if k[0] != "p":
            continue
        total += v
        _, z, level, u, cap, *_ = k
        if z == 0 and 1 % (2 ** (level - 1)) == u:
            saving += Q(v * 48, 216 * (1000 - cap))
    return saving * 10**15 // total


def run(B):
    # Disable the optional refinements. Physical widths and addresses
    # are supplied by the two functions above.
    code = (1, 0, 1, 1, 0, 0, 0)
    core.widths, core.allowed = widths, allowed
    print("word q112 tests ordinary_floor excess_floor final_floor")
    for at112 in (1, 3):
        with gzip.open(here / (word + "-" + str(at112) + ".gz")) as f:
            cert = json.load(f)
        for k, v in cert:
            if k[0] == "p":
                assert new not in k[-1] and k[-1].count(old) == 1
                k[-1][k[-1].index(old)] = new
        keys = {core.request(k, code, "555T") for k, v in cert if k[0] == "p"}
        assert all(strip == 0 for _, strip, _ in keys)
        jobs = {k: core.evaluate(k) for k in sorted(keys)}
        n, margin = core.check(code, "555T", at112, cert, B, jobs)
        extra = excess(cert)
        print(word, at112, n, margin, extra, margin + extra, flush=True)
        assert margin + extra > 0


if __name__ == "__main__":
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    run(core.revised(note, update))
