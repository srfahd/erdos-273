"""Half tests at 420 on the common digit for the location of 270."""

from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from large270 import check as prev

n, core, Q = prev.n, prev.core, prev.Q
names = ("0", "1", "00N", "01N", "00Y", "01Y", "10N", "11N")


def allowed(m, r, code, unused, cut):
    tag = code[7]
    if len(tag) == 3:
        if m == 198:
            return (r % 6 == 4) == (tag[-1] == "Y")
        if m == 270:
            return r % 6 == 4
    if m == 420:
        return r % 6 == 4 and r // 2 % 2 == int(tag[0])
    return prev.allowed(m, r, prev.code, None, cut)


def cell(z, q, L, b, c, caps, count):
    d, e, f = caps
    H = Q(max(0, min(800, L) - d), 1000 - d)
    v5 = Q(200, 1000 - d)
    v7 = Q(1000, 7 * (1000 - e))

    def loss(i):
        return Q(max(0, 1000 * min(6, i) - 7 * e), 7 * (1000 - e))

    assert b <= 6 and c <= 10
    U = loss(b)
    V = Q(max(0, 1000 * c - 11 * f), 11 * (1000 - f))
    outside = 2 + int(z == 1 and q % 2 == 0) - int(q % 4 == 1)
    J = max(Q(), 1 - H - outside * v5) * (loss(b + count) - U)
    assert 0 <= J <= (1 - H - v5) * (1 - U - v7)
    return H, U, V, J, Q()


def physical(z, q, j, caps, params):
    tag = params[0]
    parity = int(tag[0])
    L = 208 + 240 * (z == 0) + (40 + 200 * z) * (q % 2) + 200 * (q % 4 == 1)
    if len(tag) == 3 and z == 1 and j == int(tag[1]):
        L += 200
    b = int(q % 2 == 0) + z * (1 + (j % 3 == 0))
    count = 1 + z + int(z == 1 and q % 2 == parity)
    return cell(z, q, L, b, 1 + z, caps, count)


def run(tag, B):
    code = (*prev.code[:7], tag)
    with gzip.open(here / (tag + ".gz")) as stream:
        cert = json.load(stream)
    keys = {core.request(k, code, "555T") for k, v in cert if k[0] == "p"}
    assert all(strip == 0 for _, strip, _ in keys)
    jobs = {k: core.evaluate(k) for k in keys}
    tests, margin = core.check(code, "555T", None, cert, B, jobs)
    print(tag, tests, margin, flush=True)
    assert margin > 0


def install():
    core.allowed = allowed
    core.factors = lambda *args: prev.prev.terms(*args)[:3]
    n.physical = physical


if __name__ == "__main__":
    assert sys.argv[3:] in (["--signed"], ["--fast"])
    assert {q.stem for q in here.glob("*.gz")} == set(names)
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    B = core.revised(note, update)
    install()
    print("tag tests margin")
    for tag in names:
        run(tag, B)
