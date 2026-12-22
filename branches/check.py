"""Run the 89-smooth prefix certificate and the unrestricted tail comparison."""

import os
import subprocess as sp
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction as F
from pathlib import Path
from tempfile import TemporaryDirectory

from adaptive import check as t

from .expand import expanded
from .tail import bounds
from .transfers import transfers

ROOT = Path(__file__).resolve().parent
SRC = ROOT.parent / "adaptive"
PARTS = 12


def build(tmp, src, *flags):
    out = tmp / src.stem
    sp.run(
        [
            os.environ.get("CXX", "c++"),
            "-std=c++17",
            "-O3",
            "-ftrapv",
            *flags,
            src,
            "-o",
            out,
        ],
        check=True,
    )
    return out


def compute(tmp):
    stage = build(tmp, SRC / "stages.cpp")
    pay = build(tmp, SRC / "replay_pay.cpp")

    def record(j):
        data = sp.check_output([stage, str(j)], text=True)
        sp.run([pay], text=True, input=data, check=True, stdout=sp.PIPE)
        return data

    with ThreadPoolExecutor(max_workers=2) as pool:
        return "".join(pool.map(record, range(4, 24)))


def prepare(stages):
    t.LIMIT = 89
    raw, credit, tags, weights = t.tables(stages)
    assert t.TARGET == F(179085, 10**6)
    far, large = bounds(stages)
    assert far < F(376, 10**9) and large < F(285, 10**9)
    rest = far + large
    high, huge = bounds()
    assert high < F(7, 10**9) and huge < F(200, 10**9)
    assert F(999999650, 10**9) + high + huge < 1
    assert raw < F(1179084224, 10**9)
    assert rest < F(661, 10**9)
    assert raw + rest < 1 + t.TARGET
    print(
        "outside",
        float(rest),
        "raw + tail - threshold",
        float(raw + rest - t.TARGET),
        flush=True,
    )
    enc = t.encode(credit, tags, weights)
    return enc + transfers(stages, t.H), enc + expanded(stages, t.H, 6000, 37, 700)


def examine(tmp, data, final):
    search = build(tmp, SRC / "replay.cpp", "-DBRANCH_TRANSFERS")
    verify = build(tmp, ROOT / "verify.cpp")

    def bucket(i):
        path = tmp / f"leaves{i}"
        with path.open("w") as out:
            run = sp.run(
                [search, str(i), str(PARTS)],
                input=data,
                text=True,
                stdout=out,
                stderr=sp.PIPE,
                check=True,
            )
        nodes, n = map(int, run.stderr.split())
        out = sp.check_output([verify, path, str(n)], text=True, input=final)
        counts = []
        for j, line in enumerate(out.splitlines()):
            k, seen, a, missed, b = line.split()
            assert int(k) == j and seen == "visited" and missed == "failed"
            counts.extend([int(a), int(b)])
        assert len(counts) == 6 and counts[0] == n and counts[-1] == 0
        return [nodes, *counts]

    total = [0] * 7
    print("bucket visits leaves branch180 tested180 branch210 tested210 open")
    with ThreadPoolExecutor(max_workers=min(PARTS, os.cpu_count() or 1)) as pool:
        for i, row in enumerate(pool.map(bucket, range(PARTS))):
            print(i, *row, flush=True)
            total = [a + b for a, b in zip(total, row)]
    print("total", *total)
    print("PASS")


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    with TemporaryDirectory() as work:
        tmp = Path(work)
        examine(tmp, *prepare(compute(tmp)))


if __name__ == "__main__":
    main()
