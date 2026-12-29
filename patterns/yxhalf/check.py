"""Restrict 88 and 396 to the half of 28 in YX."""

from pathlib import Path
from functools import cache
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from yxfixed import check as prev

core, n, Q = prev.core, prev.n, prev.Q


def allowed(m, r, code, target, cut):
    if m == 112:
        return r % 8 == 0
    if not prev.allowed(m, r, code, len(prev.chain), cut):
        return False
    return m != target or r % 4 == 2


@cache
def physical(z, q, j, caps, y):
    H, U, V, J, _ = prev.physical(z, q, j, caps, y)
    if q != 0:
        return H, U, V, J, Q()
    d, e, f = caps
    b = 2 + z * (1 + (j % 3 == 0))
    loss = lambda t: Q(max(0, 1000 * t - 7 * e), 7 * (1000 - e))
    U = loss(b)
    outside = Q(200 * (2 + z), 1000 - d)
    J = max(Q(), 1 - H - outside) * (loss(b + 1 + z) - U)
    assert 0 <= J <= (1 - H - Q(200, 1000 - d)) * (1 - U - Q(1000, 7 * (1000 - e)))
    return H, U, V, J, Q()


def install():
    prev.install()
    n.physical = physical
    prev.factors.cache_clear()
    core.allowed = allowed


def run(target, y, B):
    tag = f"{target}-{y}"
    code = (*prev.base, y)
    with gzip.open(here / (tag + ".gz")) as stream:
        cert = json.load(stream)
    keys = [prev.request(k, code, "555T") for k, v in cert if k[0] == "p"]
    jobs = {k: prev.trial.prices(k) for k in set(keys)}
    tests, margin = core.check(code, "555T", target, cert, B, jobs)
    print(tag, tests, sum(r[1] is not None for r in keys), margin, flush=True)
    assert margin > 0


if __name__ == "__main__":
    assert sys.argv[3:] in (["--signed"], ["--fast"])
    pairs = [(m, y) for m in (88, 396) for y in range(2)]
    assert {p.stem for p in here.glob("*.gz")} == {f"{m}-{y}" for m, y in pairs}
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    B = core.revised(note, update)
    install()
    print("case tests union margin")
    for args in pairs:
        run(*args, B)
