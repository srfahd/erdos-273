"""Remove a strip at exact rank one of 5 for targets sharing the digit of 100."""

from copy import copy
from fractions import Fraction as Q
from math import ceil
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from caseB555T import check as prev
from row270 import sieve

n, core, u = prev.n, prev.core, prev.u


def key(k, code, cut):
    _, z, level, r, d, e, f, order = k
    original, strip, delta = u.request(k, code, cut)
    assert not strip and not delta
    use = 0
    if z < 2 and (level == 1 or r % 2):
        prefix = [10]
        if z == 0:
            prefix.extend((30, 150))
        if level >= 2:
            prefix.append(100)
            if z == 1:
                prefix.append(60)
            if level == 3 and r == 1:
                prefix.append(40)
        width = sum(200 if m in (10, 30, 40, 60) else 40 for m in prefix)
        if d <= width and order[: len(prefix)] == prefix:
            use = level
    return original, use


def prices(req):
    original, use = req
    gross = core.task(original)
    if not use:
        return gross
    shape, caps, order, H = original
    delta = Q(40, 1000 - caps[0])
    for remove in (False, True):
        labels = {
            m: (a, b, 0, d, e)
            for m, (a, b, c, d, e) in core.mixed.items()
            if c <= 1 and d + e and not (remove and m in (70, 210))
        }
        if "--fast" in sys.argv:
            base = copy(sieve.accelerated(shape))
            base.labels = core.mixed | labels
            perm = sorted(order, key=lambda m: m not in labels)
            items = [
                base.prices(
                    (b, 0) if use == 1 else None, dict(zip(core.P, caps)), 0, perm
                )
                for b in (range(2) if use == 1 else [0])
            ]
        else:
            events = [
                (size, {m: t[2:] for m, t in labels.items() if t[0] <= a and t[1] <= b})
                for (a, b), (size, _) in sieve.histogram(
                    shape, sieve.A, sieve.J
                ).items()
                if use != 1 or a == 1
            ]
            items = [sieve.experiment(caps, 5, 0)(order, events)]
        for m in labels:
            if remove:
                gross[m] += ceil(delta * sum(t[m] for t in items))
            else:
                gross[m] -= int(delta * sum(max(0, t[m] - 1) for t in items))
    return {m: max(0, p) for m, p in gross.items()}


if __name__ == "__main__":
    assert sys.argv[3:] in (["--signed"], ["--fast"])
    assert {p.stem for p in here.glob("*.gz")} == {"GT-A"}
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    B = core.revised(note, update)
    n.physical = prev.physical
    core.factors = lambda *args: prev.terms(*args)[:3]
    core.allowed = prev.allowed
    core.request = key
    code = (1, 0, 1, 1, 0, 0, 0, 1, 1, 1, 1, 1)
    with gzip.open(here / "GT-A.gz") as stream:
        cert = json.load(stream)
    keys = {key(k, code, "555T") for k, v in cert if k[0] == "p"}
    jobs = {r: prices(r) for r in keys}
    tests, margin = core.check(code, "555T", None, cert, B, jobs)
    changed = sum(key(k, code, "555T")[1] > 0 for k, v in cert if k[0] == "p")
    print("tests", tests, "refined", changed, "margin", margin)
    assert margin > 0
    print("PASS")
