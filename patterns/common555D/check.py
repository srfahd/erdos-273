"""The orientation and mandatory addresses in 555D after agreement at five."""

from functools import cache
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from unionR1L import check as prev
from group420.bundle import special

core, n, Q = prev.core, prev.n, prev.Q
names = [f"{i:03b}" for i in (0, 2, 3, 4, 5, 6, 1)] + ["111A", "111B", "111C", "S", "L", "R"]


def allowed(m, r, code, unused, cut):
    if m == 256:
        return r % 2 == 0
    if m == 270:
        if code[11] == "S":
            return r % 2 == 1
        if code[11] in ("L", "R"):
            return r % 6 == (4 if code[11] == "L" else 0)
    return prev.allowed(m, r, code[:11], None, cut)


@cache
def physical(z, q, j, caps, params):
    s, h, p, branch, tag, y = params
    d, e, f = caps
    H, U, V, _, _ = prev.physical(z, q, j, caps, params[:4])
    if (tag == "L" and z == 1 or tag == "R" and z == 0) and j == y:
        L = 408 + 240 * (z == 0) + (40 + 200 * z) * (q % 2) + 200 * (q % 4 == 1)
        H = Q(max(0, min(800, L) - d), 1000 - d)
    b = int(q % 2 == 0) + z + int(z == 1 and branch >= 3 and j % 3 == 0)
    count = 1 + z
    v = Q(200, 1000 - d)
    bigger = Q(max(0, 1000 * (b + count) - 7 * e), 7 * (1000 - e))
    J = max(Q(), 1 - H - (2 + z) * v) * (bigger - U)
    assert 0 <= J <= (1 - H - v) * (1 - U - Q(1000, 7 * (1000 - e)))
    return H, U, V, J, Q()


def request(key, code, cut):
    _, z, level, r, d, e, f, order = key
    original, strip, delta = prev.request(key, code, cut)
    assert not strip and not delta
    return original, z == 1 and 2000 <= 7 * (1000 - e)


@cache
def price(req):
    original, grouped = req
    if grouped:
        return special(original, (70, 210))
    return core.evaluate((original, 0, Q()))


def install():
    core.allowed = allowed
    core.factors = prev.factors
    core.request = request
    n.physical = physical


def run(tag, B):
    with gzip.open(here / (tag + ".gz")) as stream:
        cert = json.load(stream)
    for branch in ((4, 5) if len(tag) == 1 else (" ABC".index(tag[3:] or " "),)):
        for y in (range(3) if tag == "L" else (0,)):
            bits = "111" if len(tag) == 1 else tag[:3]
            code = (1, 0, 1, 1, 0, 0, 0, *map(int, bits), branch, tag, y)
            keys = [request(k, code, "555D") for k, v in cert if k[0] == "p"]
            jobs = {k: price(k) for k in set(keys)}
            tests, margin = core.check(code, "555D", None, cert, B, jobs)
            print(tag, branch, y, tests, sum(g for k, g in keys), margin, flush=True)
            assert (margin > 0) == (tag != "R")


if __name__ == "__main__":
    assert sys.argv[3:] in (["--signed"], ["--fast"])
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    B = core.revised(note, update)
    install()
    print("case branch ninth tests grouped margin")
    for tag in names:
        run(tag, B)
