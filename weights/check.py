"""Rebuild row tariffs, test every branch and charge the higher primes."""

import argparse
import subprocess as sp
import sys
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from pathlib import Path
from tempfile import TemporaryDirectory

from dozen.check import HERE as DOZEN
from dozen.check import OLD, SPECS, SRC, build, prepare, regenerate, t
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


def exterior(tmp, margin, basic):
    correction = Fraction()
    if not basic:
        binary = build(tmp, HERE / "local.cpp")
        output = sp.check_output([binary], text=True)
        assert output == (HERE.parent / "checks/weights-local.txt").read_text()
        correction = 29 * Fraction(8, 4000000)
        print(output.splitlines()[-1], "local cost", correction, flush=True)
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
        assert margin > Fraction(v[-1], 10**15) + correction


def verify(tmp, jobs, basic, wide=False):
    prefix = build(tmp, HERE / "prefix.cpp")
    flags = ["-DDOZEN", "-DPOWERS"]
    if wide:
        flags.append("-DWIDE")
    verifier = build(tmp, OLD / "verify.cpp", *flags)
    main, extra, late = tmp / "first/main", tmp / "first/extra", tmp / "second/late"
    if wide:
        assert not basic
        (tmp / "retry").mkdir()
        retry = build(tmp / "retry", OLD / "verify.cpp", *flags, "-DCONDITIONAL")
        inputs = [(main, verifier), (tmp / "third/fitted", retry)]
    else:
        example = build(tmp, HERE / "example.cpp")
        # The diagnostic keeps the original threshold irrespective of the search.
        with main.open("rb") as f:
            head = f.readline().split()
            head[1] = str(183100 * (int(head[0]) // 10**6)).encode()
            sp.run([example], input=b" ".join(head) + b"\n" + f.read(), check=True)
        inputs = [(main, verifier), (extra, verifier)]
        if not basic:
            inputs.append((tmp / "third/fitted", verifier))
    leaves = tmp / "leaves"
    with main.open("rb") as f, leaves.open("wb") as out:
        r = sp.run([prefix, "0", "1"], stdin=f, stdout=out, stderr=sp.PIPE, check=True)
    nodes, n = map(int, r.stderr.split())
    rows = leaves.read_text().splitlines()
    assert len(rows) == n and all(len(r.split()) == 20 for r in rows)
    print("nodes", nodes, "leaves", n, flush=True)

    def evaluate(i):
        batch = rows[i::jobs]
        for fees, binary in inputs:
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


def probe(tmp, rebuild, stages, crossings, target=184250):
    more = (HERE / "stage113.txt").read_text()
    edge = (HERE / "cross113.txt").read_text()
    if rebuild:
        for folder, source, argv, data, expected in [
            (SRC, "stages", ["29"], None, more),
            (SRC, "replay_pay", [], more, (HERE / "pay113.txt").read_text()),
            (DOZEN, "cross", ["29"], None, edge),
        ]:
            binary = build(tmp, folder / (source + ".cpp"))
            assert sp.check_output([binary, *argv], input=data, text=True) == expected
    t.PRIMES += (101, 103, 107, 109, 113)
    SPECS[113] = (target, (), 41614828 + 10**6 * (target - 184250), 32)
    return prepare(stages + more, crossings + edge, 113)


def diagnostic(tmp):
    fit = build(tmp, HERE / "fit.cpp")
    for name in ("first/main", "first/extra", "third/fitted"):
        print("diagnostic", name, flush=True)
        with (tmp / name).open("rb") as f:
            sp.run(
                [fit, tmp / "second/late", "0" if name.endswith("extra") else "1100"],
                stdin=f,
                check=True,
            )
    print("Single-branch diagnostic only")


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    parser = argparse.ArgumentParser()
    parser.add_argument("--rebuild", action="store_true")
    parser.add_argument("--jobs", type=int, default=5)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--basic", action="store_true")
    mode.add_argument("--probe113", action="store_true")
    opts = parser.parse_args()
    assert opts.jobs > 0
    with TemporaryDirectory() as work:
        tmp = Path(work)
        stages = (DOZEN / "stages.txt").read_text()
        crossings = (DOZEN / "cross.txt").read_text()
        if opts.rebuild and not opts.probe113:
            regenerate(tmp, stages, crossings)
        tasks = {"first": ["main", "extra"], "second": ["late"]}
        if not opts.basic:
            SPECS[109] = (183500, (), 468769697, 32)
            tasks["third"] = ["fitted"]
        if opts.probe113:
            data, extra, margin = probe(tmp, opts.rebuild, stages, crossings)
        else:
            data, extra, margin = prepare(stages, crossings, 109)
        with ThreadPoolExecutor(min(opts.jobs, 3)) as pool:
            futures = [
                pool.submit(tables, tmp / name, data, extra, names)
                for name, names in tasks.items()
            ]
            if not opts.probe113:
                futures.append(pool.submit(exterior, tmp, margin, opts.basic))
            for job in futures:
                job.result()
        if opts.probe113:
            diagnostic(tmp)
            return
        verify(tmp, opts.jobs, opts.basic)
        print("PASS")


if __name__ == "__main__":
    main()
