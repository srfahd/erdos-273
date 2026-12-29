"""Reprice the original vectors for four keys, separating 198 and 270."""

import gzip
import json
import sys
from fractions import Fraction as Q
from itertools import product
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root))
from extend355.confirm import core, verifier, shapes

original = core.low
zones = (0, 1, 3, 5)
residue = {3 * (r % 2) + r % 3: r for r in range(6)}


def prices(cert, g, k, jobs):
    weight = 0
    for row, v in cert:
        if row[0] != "p":
            continue
        weight += v
        pair = core.request(g, row, k)
        if pair not in jobs:
            jobs[pair] = core.compute_price(pair)
    assert weight > 0
    return weight


def values(g, k, cert, jobs, total, flags):
    # For each of the two moduli the original charge is unrestricted.
    inc = {}

    def watch(*a, **kw):
        assert a[1] == k and k[-1] == "2"
        L = a[2]
        for m in (198, 270):
            c = [sum(L[p, m] for p in core.positions(6, r)) for r in range(6)]
            for z in zones:
                inc[m, z] = Q(max(c) - c[residue[z]], core.S)
        return original(*a, **kw)

    core.low = watch
    try:
        try:
            bound = core.check(
                g,
                k,
                cert,
                jobs,
                verifier.B,
                keep70=True,
                boost=True,
                parity112=flags[0],
                parity352=flags[1],
                parity448=flags[2],
                tail_grid=True,
            )
        except AssertionError as err:
            ((label, gap),) = err.args
            assert label == k and gap <= 0
            bound = gap * 10**15 // total
    finally:
        core.low = original
    # Round each increment down once after adding the two savings.
    return {
        (a, b): bound + (inc[198, a] + inc[270, b]) * 10**15 // total
        for a, b in product(zones, repeat=2)
    }


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired"}
    verifier.start(*map(Path, sys.argv[1:3]))
    all_bounds = []
    for g in ("330T", "331T", "333D", "333T", "335T", "551T", "553T", "555D", "555T"):
        shapes(g)
        charged = [*core.mixed, *core.retained(g)]
        assert all(charged.count(m) == 1 for m in (198, 270))
        folder = root / ("bothD" if g.endswith("D") else "allT") / g
        jobs = {}
        for k in ("0102", "0112", "1002", "1102"):
            files = sorted(folder.glob(f"{g}-{k}-*.gz"))
            assert files
            best = {}
            for f in files:
                cert = json.load(gzip.open(f))
                w = prices(cert, g, k, jobs)
                for b, c in product("LS", repeat=2):
                    flags = ("E" if k[0] == "1" else "L") + b + c
                    for (x, y), v in values(g, k, cert, jobs, w, flags).items():
                        j = (x, y, b, c)
                        best[j] = max(best.get(j, v), v)
            assert len(best) == 64
            for x, y in product(zones, repeat=2):
                block = [best[x, y, b, c] for b, c in product("LS", repeat=2)]
                print(g, k, x, y, *block)
                all_bounds += block
            print(
                "key",
                g,
                k,
                len(files),
                sum(v > 0 for v in best.values()),
                min(best.values()),
                max(best.values()),
                flush=True,
            )
    print(
        "cells",
        len(all_bounds),
        "positive",
        sum(v > 0 for v in all_bounds),
        "minimum",
        min(all_bounds),
        "maximum",
        max(all_bounds),
    )
    print("PASS")


if __name__ == "__main__":
    run()
