"""Verify the uniform prefix through 113 and three profiles for all later primes."""

import argparse
import subprocess as sp
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction as F
from pathlib import Path
from tempfile import TemporaryDirectory

from weights.check import (
    DOZEN,
    build,
    probe,
    regenerate,
    tables,
    verify,
)
from weights.check import HERE as WEIGHTS


def prefix(tmp, jobs):
    fit = build(tmp, WEIGHTS / "fit.cpp", "-DWIDE")
    with (tmp / "third/fitted").open("rb") as f:
        head = f.readline().split()
        head[1] = str(184250 * (int(head[0]) // 10**6)).encode()
        out = sp.check_output(
            [fit, tmp / "second/late", "0"], input=b" ".join(head) + b"\n" + f.read()
        )
    print("Fixed phases at t = 0.184250", out.decode(), sep="\n", flush=True)
    verify(tmp, jobs, False, wide=True)


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    parser = argparse.ArgumentParser()
    parser.add_argument("--rebuild", action="store_true")
    parser.add_argument("--prefix-only", action="store_true")
    parser.add_argument("--jobs", type=int, default=7)
    opts = parser.parse_args()
    assert opts.jobs > 0
    with TemporaryDirectory() as work:
        tmp = Path(work)
        stages = (DOZEN / "stages.txt").read_text()
        crossings = (DOZEN / "cross.txt").read_text()
        if opts.rebuild:
            regenerate(tmp, stages, crossings)
        data, extra, margin = probe(tmp, opts.rebuild, stages, crossings, 184600)
        assert margin > F(391614828, 10**12)
        tasks = {"first": ["main"], "second": ["late"], "third": ["fitted"]}
        with ThreadPoolExecutor(min(opts.jobs, 4)) as pool:
            futures = [
                pool.submit(tables, tmp / name, data, extra, names)
                for name, names in tasks.items()
            ]
            if not opts.prefix_only:
                from cut.tail import exterior

                futures.append(pool.submit(exterior, tmp, margin))
            for f in futures:
                f.result()
        prefix(tmp, opts.jobs)
        print("PASS prefix" if opts.prefix_only else "PASS")


if __name__ == "__main__":
    main()
