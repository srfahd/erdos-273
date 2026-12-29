"""Both 1002 and 1102 with 270 small, retaining the full charge at 198."""

import gzip
import json
import sys
from itertools import product
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root))
from extend355.confirm import core, verifier, shapes


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired"}
    verifier.start(*map(Path, sys.argv[1:3]))
    all_bounds = []
    for g in ("330T", "331T", "333D", "333T", "335T", "551T", "553T", "555D", "555T"):
        shapes(g)
        folder = root / ("bothD" if g.endswith("D") else "allT") / g
        jobs = {}
        for prefix in ("100", "110"):
            k = prefix + "3"
            for b, c in product("LS", repeat=2):
                suffix = "F"
                if prefix == "100" and g == "333T":
                    suffix = "FSS" if b == c == "S" else "FL"
                if prefix == "100" and g == "555T":
                    suffix = "F" + b
                f = folder / f"{g}-{prefix}2-{suffix}.gz"
                cert = json.load(gzip.open(f))
                for row, v in cert:
                    if row[0] == "p":
                        pair = core.request(g, row, k)
                        if pair not in jobs:
                            jobs[pair] = core.compute_price(pair)
                v = core.check(
                    g,
                    k,
                    cert,
                    jobs,
                    verifier.B,
                    keep70=True,
                    boost=True,
                    parity112="E",
                    parity352=b,
                    parity448=c,
                    tail_grid=True,
                )
                print(g, k, "E" + b + c, f.name, v, flush=True)
                all_bounds.append(v)
    print("cells", len(all_bounds), "minimum", min(all_bounds))
    assert len(all_bounds) == 72 and min(all_bounds) > 0
    print("PASS")


if __name__ == "__main__":
    run()
