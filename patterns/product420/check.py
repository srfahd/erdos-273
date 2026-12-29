"""Two-digit union and intersection credits on the half of 28 in 555T."""

from functools import cache
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from join420R1 import check as trial

core, n, Q = trial.core, trial.n, trial.Q
base = (1, 0, 1, 1, 0, 0, 0, 1, 1, 1, 3, 1, 0, 2)
names = ("Xa", "Xb", "Xc", "N0q", "N2q")


def allowed(m, r, code, unused, cut):
    if not trial.allowed(m, r, base, None, cut):
        return False
    tag = code[7]
    z = r % 3 + 3 * (r % 2)
    if m == 330:
        return (z == 1) == (tag != "Xa")
    if tag.startswith("X"):
        if m == 270:
            return z != 0
        if m == 396 and tag != "Xa":
            return (z == 1) == (tag == "Xc")
        return True
    if m in (198, 396):
        return z == 5
    if m in (336, 378, 462):
        return z == 1
    if m == 88:
        return r % 8 == 2 * int(tag[1])
    if m == 112:
        return r % 16 == 0
    return True


def lengths(z, q, j, tag, k):
    L = 208 + 240 * (z == 0) + 40 * (q % 2) + 200 * (q % 4 == 1) + 200 * z * (q % 2)
    b = int(q % 2 == 0) + z * (1 + (j % 3 == 0))
    c = 1 + z
    if tag.startswith("N"):
        b += (q == 0) + int(z == 1 and j == k)
        c += int(q % 4 == int(tag[1]))
    return L, b, c


@cache
def cell(z, even, L, b, c, caps, union, has330, quarter40):
    d, e, f = caps
    H = Q(max(0, min(800, L) - d), 1000 - d)
    M = 1 - H
    v = Q(200, 1000 - d)

    def W(i):
        return Q(max(0, 1000 * (b + i) - 7 * e), 7 * (1000 - e))

    def Z(i):
        return Q(max(0, 1000 * (c + i) - 11 * f), 11 * (1000 - f))

    assert b <= 6 and c <= 10
    U, V = W(0), Z(0)
    off = (2 + int(z == 1 and even) - int(quarter40)) * v
    J = max(Q(), M - off) * (W(min(6 - b, 1 + z)) - U)
    if z == 1 and even:
        J += (min(M, 3 * v) - min(M, 2 * v)) * (W(min(1, 6 - b)) - U)
    assert 0 <= J <= (M - v) * (1 - U - Q(1000, 7 * (1000 - e)))

    budget = max(0, d - L)
    if union:
        assert z == 1 and even
        T = min(M, 2 * v)
        w = Q(200 - min(160, budget), 1000 - d)
        A = T * (W(1) - U) + w * (W(2) - W(1))
    else:
        A = Q()
        count = 1 + z + int(z == 1 and even)
        for i in range(count, 0, -1):
            shorten = min(budget, 160)
            budget -= shorten
            A += Q(200 - shorten, 1000 - d) * (W(i) - W(i - 1))
    C = v * (Z(int(z == 1 and has330)) - V)
    return H, U, V, J, M * U * V + V * A + U * C


def physical(z, q, j, caps, params):
    tag, k, union = params
    return cell(z, q % 2 == 0, *lengths(z, q, j, tag, k), caps, union, tag != "Xa", q % 4 == 1)


def refined(z, level, r):
    return z == 1 and level >= 2 and r % 2 == 0


@cache
def envelope(z, level, r, caps, code):
    if z >= 3:
        return trial.u.zeros, {}, {}, Q()
    tag = code[7]
    ks = range(3) if z == 1 and tag.startswith("N") else (0,)
    union = refined(z, level, r)
    options = [n.one(z, level, r, caps, (tag, k, union)) for k in ks]
    assert all(t[0] == options[0][0] for t in options)

    def largest(i):
        return {key: max(t[i][key] for t in options) for key in options[0][i]}

    return options[0][0], largest(1), largest(2), min(t[3] for t in options)


def request(key, code, cut):
    _, z, level, r, d, e, f, order = key
    original, strip, delta = trial.u.request(key, code, cut)
    assert not strip and not delta
    if not refined(z, level, r):
        return original, None
    # In region 1 on even eighths the length at five is constantly 208/1000.
    H = Q(max(0, 208 - d), 1000 - d)
    assert all(v in (H, 0) for row in original[3] for v in row)
    M = 1 - H
    T = min(M, Q(400, 1000 - d))

    def bands(v):
        return (tuple(core.band([v] * len(n.columns(level, r)), i) for i in range(1, 5)),) * 2

    return original, (bands(1 - T), bands(M - T))


@cache
def prices(req):
    return trial.prices(req)


def run(tag, B):
    code = (*base[:7], tag)
    with gzip.open(here / (tag + ".gz")) as stream:
        cert = json.load(stream)
    keys = [request(k, code, "555T") for k, v in cert if k[0] == "p"]
    jobs = {k: prices(k) for k in set(keys)}
    tests, margin = core.check(code, "555T", None, cert, B, jobs)
    weight = active = 0
    credit = Q()
    for k, v in cert:
        if k[0] == "p":
            _, z, level, r, d, e, f, order = k
            weight += v
            saving = envelope(z, level, r, (d, e, f), code)[3]
            credit += v * saving
            active += saving > 0
    extra = credit * 10**15 // weight
    print(tag, tests, sum(r[1] is not None for r in keys), active, margin, extra, margin + extra, flush=True)
    assert margin + extra > 0


def install():
    core.allowed = allowed
    core.request = request
    core.factors = lambda *args: envelope(*args)[:3]
    n.physical = physical


if __name__ == "__main__":
    assert sys.argv[3:] in (["--signed"], ["--fast"])
    assert {p.stem for p in here.glob("*.gz")} == set(names)
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    B = core.revised(note, update)
    install()
    print("case tests union active base credit total")
    for tag in names:
        run(tag, B)
