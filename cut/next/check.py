"""Verify every normalized prefix through 127, including all retried children."""

import argparse
import subprocess as sp
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from pathlib import Path
from tempfile import TemporaryDirectory

from weights.check import DOZEN, OLD, SPECS, SRC, build, prepare, regenerate, t, tables
from weights.check import HERE as WEIGHTS

HERE = Path(__file__).resolve().parent


def inputs(tmp, rebuild):
    stages = (DOZEN / "stages.txt").read_text()
    crossings = (DOZEN / "cross.txt").read_text()
    if rebuild:
        regenerate(tmp, stages, crossings)
    for index, prime, path in [(29, 113, WEIGHTS), (30, 127, HERE)]:
        stage = (path / f"stage{prime}.txt").read_text()
        cross = (path / f"cross{prime}.txt").read_text()
        if rebuild:
            for src, args, data, want in [
                (SRC / "stages.cpp", [str(index)], None, stage),
                (SRC / "replay_pay.cpp", [], stage, (path / f"pay{prime}.txt").read_text()),
                (DOZEN / "cross.cpp", [str(index)], None, cross),
            ]:
                exe = build(tmp, src)
                assert sp.check_output([exe, *args], text=True, input=data) == want
            print("checked", prime, flush=True)
        stages += stage
        crossings += cross
    t.PRIMES += (101, 103, 107, 109, 113, 127)
    SPECS[127] = (185200, (), 19556525, 32)
    data, extra, margin = prepare(stages, crossings, 127)
    assert margin > Fraction(19556525, 10**12)
    return data, extra


def merge(tmp, prefix):
    """Combine the two verified first-digit proposal lists, retaining one credit."""
    path = tmp / "combined"
    with (tmp / "main/main").open("rb") as a, (tmp / "fitted/fitted").open("rb") as b, path.open("wb") as stream:
        assert a.read(len(prefix)) == prefix and b.read(len(prefix)) == prefix
        stream.write(prefix)
        for rows in (6, 12):
            sizes = []
            for src in (a, b):
                r, m, n = map(int, src.readline().split())
                assert r == rows and m == 8 and n > 0
                sizes.append(n)
            stream.write(f"{rows} 8 {sum(sizes)}\n".encode())
            for src, n in zip((a, b), sizes):
                for _ in range(n):
                    stream.write(src.readline())
            for _ in range(8):
                stage = a.readline()
                assert b.readline() == stage
                stream.write(stage)
                for src, n in zip((a, b), sizes):
                    for _ in range(n):
                        size = src.readline()
                        stream.write(size)
                        for _ in range(int(size)):
                            stream.write(src.readline())
        assert not a.read() and not b.read()
    return path


def verify(tmp, jobs, combined):
    prefix = build(tmp, WEIGHTS / "prefix.cpp")
    flags = ["-DDOZEN", "-DPOWERS", "-DWIDE"]
    main = tmp / "main/main"
    fitted = tmp / "fitted/fitted"
    late = tmp / "late/late"
    basic = build(tmp, OLD / "verify.cpp", *flags)
    retry = build(tmp / "fitted", OLD / "verify.cpp", *flags, "-DCONDITIONAL")
    proj = build(tmp / "main", OLD / "verify.cpp", *flags, "-DCONDITIONAL", "-DPROJECTED")
    runs = [(main, basic), (fitted, retry), (combined, proj)]
    with main.open("rb") as f:
        run = sp.run([prefix, "0", "1"], stdin=f, check=True, text=True, capture_output=True)
    nodes, count = map(int, run.stderr.split())
    rows = run.stdout.splitlines()
    assert len(rows) == count and all(len(r.split()) == 20 for r in rows)
    print("nodes", nodes, "leaves", count, flush=True)

    def evaluate(i):
        batch = rows[i::jobs]
        for j, (fees, binary) in enumerate(runs, 1):
            if not batch:
                break
            path = tmp / f"part{i}"
            path.write_text("\n".join(batch) + "\n")
            with fees.open("rb") as f:
                p = sp.run(
                    [binary, path, str(len(batch)), late],
                    check=False,
                    stdin=f,
                    text=True,
                    stdout=sp.PIPE,
                )
            assert p.returncode in (0, 1)
            lines = p.stdout.splitlines()
            counts = []
            for h, line in enumerate(lines[-3:]):
                k, a, x, b, y = line.split()
                assert int(k) == h and a == "visited" and b == "failed"
                counts.extend([int(x), int(y)])
            assert len(counts) == 6 and counts[0] == len(batch)
            assert counts[-1] == len(lines) - 3 and bool(counts[-1]) == bool(p.returncode)
            print("batch", i, "pass", j, fees.name, *counts, flush=True)
            again = []
            for line in lines[:-3]:
                root, u, v = line.rsplit(" ", 2)
                assert root in batch and 0 <= int(u) < 180 and 0 <= int(v) < 210
                # A failure stops at the first open pair. Recheck all its siblings too.
                again.append(root)
            batch = again
        assert not batch, batch

    with ThreadPoolExecutor(jobs) as pool:
        list(pool.map(evaluate, range(jobs)))


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    parser = argparse.ArgumentParser()
    parser.add_argument("--rebuild", action="store_true")
    parser.add_argument("--jobs", type=int, default=2)
    opts = parser.parse_args()
    assert opts.jobs > 0
    with TemporaryDirectory() as work:
        tmp = Path(work)
        data, extra = inputs(tmp, opts.rebuild)
        with ThreadPoolExecutor(opts.jobs) as pool:
            jobs = [
                pool.submit(tables, tmp / name, data, extra, [name])
                for name in ("main", "fitted", "late")
            ]
            for task in jobs:
                task.result()
        combined = merge(tmp, (data + extra).encode())
        verify(tmp, opts.jobs, combined)
        print("PASS prefix 127")


if __name__ == "__main__":
    main()
