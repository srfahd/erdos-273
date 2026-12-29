"""Successive exclusions of regions and binary halves in NX."""

from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from join420R1 import check as trial

core, n, prev = trial.core, trial.n, trial.prev
code = (1, 0, 1, 1, 0, 0, 0, 1, 1, 1, 3, 1, 0, 2)
chain = (330, 462, 378, 336, 270, 112, 448, 352, 180)
halves = (88, 112)


def location(m, r):
    # Use transformed parity only for labels not divisible by three.
    return r % 6 == 4 if m in chain[:5] else (r % 6 == 0 if m == 180 else r % 2 == 0)


def allowed(m, r, params, step, cut):
    if not trial.allowed(m, r, params, None, cut):
        return False
    if m == 270 and r % 6 == 0:
        return False
    if m in chain[:step] and not location(m, r):
        return False
    if step < len(chain):
        return m != chain[step] or not location(m, r)
    if step < len(chain) + len(halves):
        return m != halves[step - len(chain)] or r % 4 == 2
    if m == 112:
        return r % 8 == 0
    if m == 88:
        return r % 8 == 4 * (step - len(chain) - len(halves))
    return True


def names():
    return [f"{m}-{int(m in chain[:5])}" for m in chain] + [f"{m}-7" for m in halves] + ['Q0', 'Q2']


def install():
    n.physical = prev.physical
    core.factors = lambda z, l, u, caps, code: prev.terms(z, l, u, caps, code[:-2])[:3]
    core.allowed = allowed
    core.request = trial.key


def run(step, tag, B):
    with gzip.open(here / (tag + ".gz")) as stream:
        cert = json.load(stream)
    keys = [trial.key(k, code, "555T") for k, v in cert if k[0] == "p"]
    jobs = {k: trial.prices(k) for k in set(keys)}
    tests, margin = core.check(code, "555T", step, cert, B, jobs)
    print(tag, tests, sum(r[1] is not None for r in keys), margin, flush=True)
    assert margin > 0


if __name__ == "__main__":
    assert sys.argv[3:] in (["--signed"], ["--fast"])
    assert {p.stem for p in here.glob("*.gz")} == set(names())
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    B = core.revised(note, update)
    install()
    print("case tests union margin")
    for step, tag in enumerate(names()):
        run(step, tag, B)
