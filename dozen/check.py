"""Uniform split prefix, first crossings, dual row counts and localization."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from contextlib import redirect_stdout
from fractions import Fraction as F
import io
import sys
import os
from pathlib import Path
import subprocess as sp
from tempfile import TemporaryDirectory

from branches.check import SRC, ROOT as OLD, build, expanded, t, PARTS

HERE = Path(__file__).resolve().parent
SPECS = {
    109: (183100, (), 68769697, 32),
    97: (180755, (), 0, 28),
    103: (181300, (103, 10**7, 62, 5, 3), 596639599, 28),
    107: (181930, (107, 40000000, 72, 6, 3), 56584751, 32),
}


def truncate(stages, crossings, limit):
    return (
        "".join(
            b + "END\n"
            for b in stages.split("END\n")[:-1]
            if int(b.split()[0]) <= limit
        ),
        "".join(b + "\n" for b in crossings.splitlines() if int(b.split()[0]) <= limit),
    )


def regenerate(tmp, stages, crossings):
    stage = build(tmp, SRC / "stages.cpp")
    pay = build(tmp, SRC / "replay_pay.cpp")
    cross = build(tmp, HERE / "cross.cpp")

    def check(j):
        data = sp.check_output([stage, str(j)], text=True)
        proof = sp.check_output([pay], text=True, input=data)
        border = sp.check_output([cross, str(j)], text=True) if j >= 9 else ""
        print("checked", j, proof.strip(), flush=True)
        return data, border, proof

    with ThreadPoolExecutor(max_workers=2) as pool:
        results = list(pool.map(check, range(4, 29)))
    assert "".join(x[0] for x in results) == stages
    assert "".join(x[1] for x in results) == crossings
    assert (
        "".join(x[2] for x in results)
        == (HERE.parent / "checks/dozen_pay.txt").read_text()
    )


def without_small(stages):
    blocks = []
    for block in stages.split("END\n")[:-1]:
        data = block.splitlines()
        if int(data[0].split()[0]) <= 37:
            n = int(data[1].split()[1])
            data[1 : 2 + n] = ["0 0"]
        blocks.append("\n".join(data) + "\nEND\n")
    return "".join(blocks)


def prepare(stages, crossings, limit):
    stages, crossings = truncate(stages, crossings, limit)
    target = F(SPECS[limit][0], 10**6)
    if 101 not in t.PRIMES:
        t.PRIMES += (101, 103, 107, 109)
    t.LIMIT = limit
    raw, credit, tags, weights = t.tables(stages)
    lines = iter(crossings.splitlines())
    delta = 0
    for q in t.PRIMES[5:]:
        if q > limit:
            break
        p, n, b, e, m, s, c, h = map(int, next(lines).split())
        assert q == p and n > b > 0 and 0 <= e <= 70 * n
        assert min(m, s, c) >= 0 and c <= h
        delta += s + c
    assert next(lines, None) is None
    t.TARGET = target
    if limit == 97:
        delta = 0
    margin = 1 + target - raw + F(delta, t.UNIT)
    print("crossings", delta, "margin", float(margin), flush=True)
    assert margin > F(SPECS[limit][2], 10**12)
    full = t.encode(credit, tags, weights) + expanded(stages, t.H, 6000, 37, 700)
    # Only the 41,...,limit columns and their corresponding credit are
    # needed with the replacements. The scalar and later costs agree.
    with redirect_stdout(io.StringIO()):
        same, c, alt, remain = t.tables(without_small(stages))
    assert same == raw and remain == weights
    t.TARGET = target
    data = t.encode(c, alt, remain).splitlines()
    extra = str(c * t.H // t.UNIT) + "\n" + "\n".join(data[3 + len(weights) :]) + "\n"
    assert int(extra.splitlines()[1]) == len(alt)
    return full, extra, margin


def generate(tmp, extra, n):
    tariff = build(tmp, HERE / "tariff.cpp")
    path = tmp / "tariffs"
    with path.open("w") as out:
        out.write(extra)
        out.flush()
        sp.run(
            [tariff, "37", "20000000000", "40000", "1800", "60"],
            input=str(n)
            + "\n"
            + "\n".join((HERE / "refs.txt").read_text().splitlines()[1 : n + 1])
            + "\n",
            text=True,
            stdout=out,
            check=True,
        )
    return path


def examine(tmp, data, extra, jobs, limit):
    flags = ["-DEXAMPLE109"] if limit == 109 else []
    search = build(tmp, HERE / "prefix.cpp", *flags)
    verify = build(tmp, OLD / "verify.cpp", "-DDOZEN", *flags)
    fn = tmp / "input"
    rates = generate(tmp, extra, SPECS[limit][3])
    with fn.open("wb") as out:
        out.write(data.encode())
        out.write(rates.read_bytes())

    if limit == 109:
        leaves = tmp / "leaf"
        with leaves.open("w") as out:
            sp.run([search, "0", "1"], input=data, text=True, stdout=out, check=True)
        assert len(leaves.read_text().splitlines()) == 1
        with fn.open("rb") as f:
            run = sp.run([verify, leaves, "1"], text=True, stdin=f, stdout=sp.PIPE)
        assert run.returncode == 1
        print(run.stdout, end="")
        a, *rest = run.stdout.splitlines()
        assert rest == [f"{i} visited 1 failed 1" for i in range(3)]
        *phases, b, c, deficit = map(int, a.split())
        assert (b, c) == (155, 3) and deficit > 0
        print("deficit", float(F(deficit, 100 * t.H)))
        binary = build(tmp, HERE / "probe20.cpp")
        with fn.open("rb") as f:
            out = sp.check_output([binary], stdin=f, text=True)
        print("20 phases, including 14 modulo 240 and 13 modulo 280")
        for i, line in enumerate(out.splitlines()):
            mode, v = map(int, line.split())
            assert mode == i and v > 0
            print(("original", "six", "twelve", "joint")[i], v, float(F(v, 100 * t.H)))
        assert len(out.splitlines()) == 4
        return
    if limit == 97:
        binary = build(tmp, HERE / "probe.cpp")
        with fn.open("rb") as f:
            out = sp.check_output([binary], stdin=f, text=True)
        for i, line in enumerate(out.splitlines()):
            mode, v = map(int, line.split())
            assert mode == i
            if i == 0:
                assert v == 958547595895554
            else:
                assert v < 0
            print(("original", "six", "twelve", "joint")[i], v, float(F(v, 100 * t.H)))
        assert len(out.splitlines()) == 4
        return

    def bucket(i):
        leaves = tmp / f"leaves{i}"
        with leaves.open("w") as out:
            run = sp.run(
                [search, str(i), str(PARTS)],
                input=data,
                text=True,
                stdout=out,
                stderr=sp.PIPE,
                check=True,
            )
        nodes, n = map(int, run.stderr.split())
        with fn.open("rb") as f:
            output = sp.check_output([verify, leaves, str(n)], text=True, stdin=f)
        row = []
        for j, line in enumerate(output.splitlines()):
            k, v, a, u, b = line.split()
            assert int(k) == j and v == "visited" and u == "failed"
            row.extend([int(a), int(b)])
        assert len(row) == 6 and row[0] == n and row[-1] == 0
        print(i, nodes, *row, flush=True)
        return [nodes, *row]

    print(
        "bucket visits leaves branch180 tested180 branch210 tested210 open", flush=True
    )
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        result = list(pool.map(bucket, range(PARTS)))
    totals = [sum(col) for col in zip(*result)]
    print("total", *totals, flush=True)


def exterior(margin, limit):
    ROW = SPECS[limit][1]
    # All arguments must refer to the same distortion profile as the prefix.
    assert ROW[0] == limit
    output = sp.check_output(
        [sys.executable, "-B", "-m", "dozen.middle", "--direct", *map(str, ROW)],
        text=True,
        cwd=HERE.parent,
    )
    print(output, end="", flush=True)
    parts = list(map(int, output.splitlines()[-1].split()))
    assert tuple(parts[:5]) == ROW and len(parts) == 10
    assert margin > F(parts[-1], 10**15)


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--rebuild",
        action="store_true",
        help="also regenerate and compare every included stage and crossing",
    )
    parser.add_argument("--jobs", type=int, default=min(PARTS, os.cpu_count() or 1))
    parser.add_argument("--limit", type=int, choices=SPECS.keys(), default=107)
    args = parser.parse_args()
    with TemporaryDirectory() as work:
        tmp = Path(work)
        stages = (HERE / "stages.txt").read_text()
        crossings = (HERE / "cross.txt").read_text()
        if args.rebuild:
            regenerate(tmp, stages, crossings)
        data, extra, margin = prepare(stages, crossings, args.limit)
        if args.limit in (103, 107):
            exterior(margin, args.limit)
        examine(tmp, data, extra, args.jobs, args.limit)
        print("PASS" if args.limit != 109 else "Unresolved branch reproduced")


if __name__ == "__main__":
    main()
