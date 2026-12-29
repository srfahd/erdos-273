"""Reprice both frontier70L certificates over normalized ternary positions."""

import gzip
import json
import sys
from functools import cache
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from frontier70L import union as u

# Region of 270, third of 180, third of 126, ninth of 378.
# The ninth of 270 is zero, within its own region.
positions = (
    (0, 0, 0, 0),
    (0, 1, 0, 0),
    (1, 0, 0, 0),
    (1, 0, 0, 1),
    (1, 0, 0, 3),
    (1, 0, 1, 0),
    (1, 0, 1, 1),
    (1, 0, 1, 2),
    (1, 0, 1, 3),
)


def params(pos):
    r, y180, y126, j378 = pos
    return (1, 1, 1, 1, r, 0, 0, y180, y126, j378)


def lengths(z, q, j, code):
    r, _, _, y180, y126, j378 = code[4:]
    L = 208 + 240 * (z == 0) + 40 * (q % 2) + 200 * (q % 4 == 1)
    L += 200 * (z == 0 and q % 2 == 1)
    L += 200 * (z == 0 and q % 2 == 0 and j % 3 == y180)
    L += 200 * (z == r and j == 0)
    b = (q % 2 == 0) + (z == 1) * (1 + (j % 3 == y126) + (j == j378))
    # Keep 198 in the mixed list and omit its optional input at 11.
    return L, b, 1 + (z == 1)


@cache
def certificate(r):
    return json.load(gzip.open(u.here / f"{r}.gz"))


def install():
    u.core.allowed = u.allowed
    u.core.factors = lambda *args: u.trial.rectangle(*args)[:3]
    u.core.widths = u.trial.widths
    u.core.request = u.query
    u.n.physical = u.physical
    u.trial.lengths = lengths


@cache
def price(req):
    return u.evaluate(req)


def run(pos, B):
    code = params(pos)
    cert = certificate(pos[0])
    jobs = {u.query(k, code, "555T") for k, v in cert if k[0] == "p"}
    prices = {job: price(job) for job in jobs}
    result = u.core.check(code, "555T", None, cert, B, prices)
    print(*pos, *result, flush=True)
    assert result[1] > 0
    return result


if __name__ == "__main__":
    assert sys.argv[3:] in (["--fast"], ["--signed"])
    install()
    note, update = map(Path, sys.argv[1:3])
    u.core.tables(note)
    B = u.core.revised(note, update)
    print("r y180 y126 j378 tests margin")
    results = [run(pos, B) for pos in positions]
    print("PASS", len(results), sum(n for n, _ in results), min(t for _, t in results))
