"""Successive exclusions using the ninth of 270 within region 1 in YX."""

from pathlib import Path
from functools import cache
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from join420R1 import check as trial

core, n, prev, Q = trial.core, trial.n, trial.prev, trial.Q
base = (1, 0, 1, 1, 0, 0, 0, 1, 1, 1, 3, 1, 0, 1)
chain = (270, 330, 396, 462, 378, 112)


def allowed(m, r, code, step, cut):
    if not trial.allowed(m, r, base, None, cut):
        return False
    if m == 270 and r % 6 == 0:
        return False
    if step == len(chain) and m == 112:
        return r % 4 == 2
    if m not in chain:
        return True
    i = chain.index(m)
    ok = r % 2 == 0 if m == 112 else r % 6 == 4
    return i > step or (ok == (i < step))


@cache
def physical(z, q, j, caps, y):
    H, U, V, J, _ = prev.physical(z, q, j, caps, base[7:12])
    if z != 1 or j != y:
        return H, U, V, J, Q()
    d, e, f = caps
    L = 408 + 240 * (q % 2) + 200 * (q % 4 == 1)
    H = Q(max(0, min(800, L) - d), 1000 - d)
    b = 1 + (q % 2 == 0) + (j % 3 == 0)
    outside = Q(200 * (2 + (q % 2 == 0) - (q % 4 == 1)), 1000 - d)
    delta = Q(max(0, 1000 * (b + 2) - 7 * e), 7 * (1000 - e)) - U
    J = max(Q(), 1 - H - outside) * delta
    assert 0 <= J <= (1 - H - Q(200, 1000 - d)) * (1 - U - Q(1000, 7 * (1000 - e)))
    return H, U, V, J, Q()


@cache
def factors(z, level, r, caps, code):
    if z >= 3:
        return trial.u.zeros, {}, {}
    return n.one(z, level, r, caps, code[-1])[:3]


@cache
def bands(level, d, y):
    # The union applies only on even q. There L is independent of the eighth.
    v = Q(200, 1000 - d)
    rows = []
    for j in range(9):
        L = 208 + 200 * (j == y)
        U = min(Q(1), Q(1000 - L, 1000 - d))
        T = min(U, 2 * v)
        assert v <= T <= U
        rows.append((1 - T, U - T))

    def band(seq, i):
        values = sorted(seq, reverse=bool(i))
        assert values[0] == values[2]
        return tuple(
            tuple(x if a >= level else Q() for a in range(1, 5))
            for x in (values[0], sum(values[3:]) / 6)
        )

    return tuple(band(seq, i) for i, seq in enumerate(zip(*rows)))


def request(k, code, cut):
    _, z, level, r, d, e, f, order = k
    original, strip, delta = trial.u.request(k, code, cut)
    assert not strip and not delta
    if z == 1 and level >= 2 and r % 2 == 0:
        return original, bands(level, d, code[-1])
    return original, None


def names():
    yield "270", 0, 9
    for step, m in enumerate(chain[1:], 1):
        for y in range(2):
            yield f"{m}-{y}", step, y

    for y in range(2):
        yield f'H{y}', len(chain), y


def install():
    n.physical = physical
    core.factors = factors
    core.allowed = allowed
    core.request = request


def run(tag, step, y, B):
    code = (*base, y)
    with gzip.open(here / (tag + ".gz")) as stream:
        cert = json.load(stream)
    keys = [request(k, code, "555T") for k, v in cert if k[0] == "p"]
    jobs = {k: trial.prices(k) for k in set(keys)}
    tests, margin = core.check(code, "555T", step, cert, B, jobs)
    print(tag, tests, sum(r[1] is not None for r in keys), margin, flush=True)
    assert margin > 0


if __name__ == "__main__":
    assert sys.argv[3:] in (["--signed"], ["--fast"])
    assert {p.stem for p in here.glob("*.gz")} == {name for name, _, _ in names()}
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    B = core.revised(note, update)
    install()
    print("case tests union margin")
    for args in names():
        run(*args, B)
