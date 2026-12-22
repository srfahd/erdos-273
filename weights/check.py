"""Rebuild row tariffs, test every branch and charge the higher primes."""

import argparse
import subprocess as sp
import sys
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from pathlib import Path
from tempfile import TemporaryDirectory

from dozen.check import HERE as DOZEN
from dozen.check import OLD, SPECS, build, prepare, regenerate
from dozen.hinge import ROWS, STRONG

HERE = Path(__file__).resolve().parent


def tables(tmp, data, extra, names):
    powers = names == ["late"]
    tmp.mkdir()
    flags = ["-DPOWERS"] if powers else []
    gen = build(tmp, DOZEN / "tariff.cpp", *flags)
    for name in names:
        refs = (
            DOZEN / "refs.txt" if name in ("main", "late") else HERE / (name + ".txt")
        )
        spec = (
            ["23", "20000000000", "20000", "700", "40"]
            if powers
            else ["37", "20000000000", "40000", "1800", "60"]
        )
        with (tmp / name).open("wb") as out, refs.open("rb") as f:
            if not powers:
                out.write((data + extra).encode())
                out.flush()
            sp.run([gen, *spec], stdin=f, stdout=out, check=True)
        print("tariff", name, flush=True)


def exterior(margin, basic):
    for row in ROWS if basic else STRONG:
        if row[0] != 109:
            continue
        out = sp.check_output(
            [sys.executable, "-B", "-m", "dozen.hinge", "--direct", *map(str, row)],
            text=True,
            cwd=HERE.parent,
        )
        print(out, end="", flush=True)
        v = tuple(map(int, out.splitlines()[-1].split()))
        assert len(v) == 11 and v[:6] == row
        assert margin > Fraction(v[-1], 10**15)


def verify(tmp, jobs, basic):
    prefix = build(tmp, HERE / "prefix.cpp")
    verifier = build(tmp, OLD / "verify.cpp", "-DDOZEN", "-DPOWERS")
    example = build(tmp, HERE / "example.cpp")

    main, extra, late = tmp / "first/main", tmp / "first/extra", tmp / "second/late"
    # The diagnostic keeps the original threshold irrespective of the search.
    with main.open("rb") as f:
        head = f.readline().split()
        head[1] = str(183100 * (int(head[0]) // 10**6)).encode()
        sp.run([example], input=b" ".join(head) + b"\n" + f.read(), check=True)
    inputs = [main, extra]
    if not basic:
        inputs.append(tmp / "third/fitted")
    leaves = tmp / "leaves"
    with main.open("rb") as f, leaves.open("wb") as out:
        r = sp.run([prefix, "0", "1"], stdin=f, stdout=out, stderr=sp.PIPE, check=True)
    nodes, n = map(int, r.stderr.split())
    rows = leaves.read_text().splitlines()
    assert len(rows) == n and all(len(r.split()) == 20 for r in rows)
    print("nodes", nodes, "leaves", n, flush=True)

    def evaluate(i):
        batch = rows[i::jobs]
        for fees in inputs:
            if not batch:
                break
            path = tmp / f"part{i}"
            path.write_text("\n".join(batch) + "\n")
            with fees.open("rb") as f:
                p = sp.run(
                    [verifier, path, str(len(batch)), late],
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
            assert counts[-1] == len(lines) - 3 and bool(counts[-1]) == bool(
                p.returncode
            )
            print("batch", i, fees.name, *counts, flush=True)
            again = []
            for line in lines[:-3]:
                root, u, v = line.rsplit(" ", 2)
                assert root in batch and 0 <= int(u) < 180 and 0 <= int(v) < 210
                again.append(root)
            # Retry every failed root with all its children, never just
            # the two phases printed when the search stopped.
            batch = again
        assert not batch, batch

    with ThreadPoolExecutor(jobs) as pool:
        list(pool.map(evaluate, range(jobs)))


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    parser = argparse.ArgumentParser()
    parser.add_argument("--rebuild", action="store_true")
    parser.add_argument("--jobs", type=int, default=5)
    parser.add_argument("--basic", action="store_true")
    opts = parser.parse_args()
    assert opts.jobs > 0
    with TemporaryDirectory() as work:
        tmp = Path(work)
        stages = (DOZEN / "stages.txt").read_text()
        crossings = (DOZEN / "cross.txt").read_text()
        if opts.rebuild:
            regenerate(tmp, stages, crossings)
        tasks = {"first": ["main", "extra"], "second": ["late"]}
        if not opts.basic:
            SPECS[109] = (183500, (), 468769697, 32)
            tasks["third"] = ["fitted"]
        data, extra, margin = prepare(stages, crossings, 109)
        with ThreadPoolExecutor(min(opts.jobs, 3)) as pool:
            futures = [
                pool.submit(tables, tmp / name, data, extra, names)
                for name, names in tasks.items()
            ]
            futures.append(pool.submit(exterior, margin, opts.basic))
            for job in futures:
                job.result()
        verify(tmp, opts.jobs, opts.basic)
        print("PASS")


if __name__ == "__main__":
    main()
