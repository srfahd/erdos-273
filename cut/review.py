"""Reproduce the fixed-phase comparison from the public review of MZK6SK."""

import argparse
import subprocess as sp
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path
from tempfile import TemporaryDirectory

from weights.check import DOZEN, build, probe
from weights.check import HERE as WEIGHTS

MODES = ("on", "off")


def generate(tmp, mode, powers):
    name = "late" if powers else "fitted"
    path = tmp / f"{name}-{mode}"
    path.mkdir()
    flags = ["-DPOWERS"] if powers else []
    binary = build(path, DOZEN / "tariff.cpp", f"-ffp-contract={mode}", *flags)
    refs = DOZEN / "refs.txt" if powers else WEIGHTS / "fitted.txt"
    spec = (
        ["23", "20000000000", "20000", "700", "40"]
        if powers
        else ["37", "20000000000", "40000", "1800", "60"]
    )
    out = path / "table"
    with refs.open("rb") as src, out.open("wb") as target:
        sp.run([binary, *spec], stdin=src, stdout=target, check=True)
    return out


def compare(tmp, files):
    data, extra, _ = probe(
        tmp,
        False,
        (DOZEN / "stages.txt").read_text(),
        (DOZEN / "cross.txt").read_text(),
        184250,
    )
    fit = build(tmp, WEIGHTS / "fit.cpp", "-DWIDE")
    print("Fixed phases at t = 0.184250. Diagnostic only.")
    print("fitted late mode0 mode1 mode2 mode3", flush=True)
    control = None
    for first in MODES:
        stream = (data + extra).encode() + files[first, False].read_bytes()
        for late in MODES:
            out = sp.check_output([fit, files[late, True], "0"], input=stream)
            entries = [tuple(map(int, row.split())) for row in out.splitlines()]
            assert [i for i, _ in entries] == list(range(4))
            values = [v for _, v in entries]
            if control is None:
                control = values[0]
            assert values[0] == control
            print(first, late, *values, flush=True)


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=2)
    args = parser.parse_args()
    with TemporaryDirectory() as work:
        tmp = Path(work)
        with ThreadPoolExecutor(max_workers=args.jobs) as pool:
            jobs = {
                (m, p): pool.submit(generate, tmp, m, p)
                for m, p in product(MODES, (False, True))
            }
            files = {k: job.result() for k, job in jobs.items()}
        compare(tmp, files)


if __name__ == "__main__":
    main()
