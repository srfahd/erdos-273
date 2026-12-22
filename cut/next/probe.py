"""Reproduce the 127 experiment. There is no uniform certificate at this cutoff."""

import argparse
import subprocess as sp
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory

from weights.check import DOZEN, SPECS, SRC, build, prepare, t, tables
from weights.check import HERE as WEIGHTS

HERE = Path(__file__).resolve().parent


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    parser = argparse.ArgumentParser()
    parser.add_argument("--rebuild", action="store_true")
    args = parser.parse_args()
    with TemporaryDirectory() as work:
        tmp = Path(work)
        stage = (HERE / "stage127.txt").read_text()
        cross = (HERE / "cross127.txt").read_text()
        if args.rebuild:
            for src, argv, stdin, want in [
                (SRC / "stages.cpp", ["30"], None, stage),
                (SRC / "replay_pay.cpp", [], stage, (HERE / "pay127.txt").read_text()),
                (DOZEN / "cross.cpp", ["30"], None, cross),
            ]:
                exe = build(tmp, src)
                assert sp.check_output([exe, *argv], text=True, input=stdin) == want
        t.PRIMES += (101, 103, 107, 109, 113, 127)
        SPECS[127] = (185200, (), 19556525, 32)
        data, extra, margin = prepare(
            (DOZEN / "stages.txt").read_text()
            + (WEIGHTS / "stage113.txt").read_text()
            + stage,
            (DOZEN / "cross.txt").read_text()
            + (WEIGHTS / "cross113.txt").read_text()
            + cross,
            127,
        )
        print("Proposed escape only", float(margin), flush=True)
        with ThreadPoolExecutor(3) as pool:
            jobs = [
                pool.submit(tables, tmp / name, data, extra, [name])
                for name in ("main", "fitted", "late")
            ]
            leaf = build(tmp, HERE / "leaf.cpp")
            for j in jobs:
                j.result()

        def score(name):
            with (tmp / name / name).open("rb") as f:
                out = sp.check_output(
                    [leaf, tmp / "late/late", HERE / "phases.txt"], stdin=f, text=True
                )
            lines = out.splitlines()
            assert len(lines) == 21
            return [int(line.split()[2]) for line in lines]

        with ThreadPoolExecutor(2) as pool:
            a, b = pool.map(score, ("main", "fitted"))
        print("Case, main and fitted forest deficits (0 if closed)")
        for i, (u, v) in enumerate(zip(a, b), 1):
            print(i, u, v)
        print("Unresolved diagnostic cases", sum(min(u, v) > 0 for u, v in zip(a, b)))


if __name__ == "__main__":
    main()
