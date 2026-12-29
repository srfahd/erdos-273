"""Reproduce the failed transfer of the G150011 weights to 331D-ESL-010."""

import sys
import gzip
import json
from pathlib import Path
from verify import core, verifier, address, here


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired"}
    verifier.start(*map(Path, sys.argv[1:3]))
    branch = address("010")
    grid, key = "331D", "1010Y"
    for label in ("G150011", "BASE010"):
        cert = json.load(gzip.open(here / grid / f"ESL-{label}.gz"))
        prices = {}
        weight = 0
        for row, v in cert:
            if row[0] != "p":
                continue
            job = core.request(grid, row, key, physical=branch)
            prices[job] = core.compute_price(job)
            weight += v
        assert weight > 0
        try:
            margin = core.check(
                grid,
                key,
                cert,
                prices,
                verifier.B,
                keep70=True,
                boost=True,
                parity112="E",
                parity352="S",
                parity448="L",
                physical=branch,
                tail_grid=True,
            )
        except AssertionError as error:
            ((failed, gap),) = error.args
            assert failed == key and label == "G150011" and gap < 0
            margin = gap * 10**15 // weight
        assert (margin > 0) == (label == "BASE010")
        print(grid, key, "ESL", "010", label, margin)
    print("PASS")


if __name__ == "__main__":
    run()
