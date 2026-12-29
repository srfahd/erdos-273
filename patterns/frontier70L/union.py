"""Reprice the two trials under the extra hypothesis of distinct target digits."""

import gzip
import json
import sys
from pathlib import Path
from functools import cache

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here))
import check as trial
from unionR1L import check as digits

n = trial.n
core = trial.core
Q = trial.Q


def allowed(m, r, code, unused, cut):
    if m in (396, 420, 462):
        return True
    return trial.allowed(m, r, code, unused, cut)


@cache
def physical(z, q, j, caps, code):
    H, U, V, _, _ = trial.physical(z, q, j, caps, code)
    joint = Q()
    if z == 1:
        _, b, _ = trial.lengths(z, q, j, code)
        v = Q(200, 1000 - caps[0])
        e = caps[1]
        bigger = Q(max(0, 1000 * (b + 1) - 7 * e), 7 * (1000 - e))
        joint = max(Q(), 1 - H - 2 * v) * (bigger - U)
        assert 0 <= joint <= (1 - H - v) * (1 - U - Q(1000, 7 * (1000 - e)))
    return H, U, V, joint, Q()


@cache
def bands(level, u, caps, code):
    v = Q(200, 1000 - caps[0])
    pairs = []
    for j in range(9):
        masses = [1 - physical(1, q, j, caps, code)[0] for q in n.columns(level, u)]
        pairs.append([(min(U, 2 * v), U - min(U, 2 * v)) for U in masses])

    def rows(i):
        # Both coefficient arrays decrease in the same binary and ternary order.
        work = [sorted((r[i] for r in row), reverse=True) for row in pairs]
        values = []
        for a in range(1, 5):
            ordered = sorted(core.band(row, a) for row in work)
            assert ordered[-1] == ordered[-3]
            values.append((ordered[-1], sum(ordered[:6]) / 6))
        return tuple(zip(*values))

    plus = tuple(tuple(1 - vv if vv else Q() for vv in row) for row in rows(0))
    plain = rows(1)
    assert all(0 <= a <= 1 - v for mat in (plus, plain) for row in mat for a in row)
    return plus, plain


def query(key, code, cut):
    _, z, l, u, d, e, f, order = key
    extra = bands(l, u, (d, e, f), code) if z == 1 else None
    return z, trial.base_request(key, code, cut), extra


def evaluate(req):
    z, job, extra = req
    if z == 1:
        return digits.union((*job, extra))
    return trial.evaluate((z, job))


def run(r, B):
    code = (1, 1, 1, 1, r, 0, 0)
    cert = json.load(gzip.open(here / f"{r}.gz"))
    jobs = {query(k, code, "555T") for k, v in cert if k[0] == "p"}
    prices = {job: evaluate(job) for job in jobs}
    tests, margin = core.check(code, "555T", None, cert, B, prices)
    print(r, tests, margin)
    assert margin > 0


if __name__ == "__main__":
    assert sys.argv[3:] in (["--fast"], ["--signed"])
    core.allowed = allowed
    core.factors = lambda *args: trial.rectangle(*args)[:3]
    core.widths = trial.widths
    core.request = query
    n.physical = physical
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    B = core.revised(note, update)
    print("region270 tests margin")
    for r in range(2):
        run(r, B)
