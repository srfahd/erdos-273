"""Reproduce the fixed-class diagnostic through prime 131."""

from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess as sp
from concurrent.futures import ThreadPoolExecutor
from weights.check import DOZEN, SPECS, SRC, build, prepare, t, tables
from weights.check import HERE as WEIGHTS
from cut.next.check import merge

HERE = Path(__file__).resolve().parent
PREV = WEIGHTS.parent / "cut/next"


def evaluate(tmp, rebuild=False, rectangles=False):
    stages = (DOZEN / "stages.txt").read_text()
    crosses = (DOZEN / "cross.txt").read_text()
    for q, folder in [(113, WEIGHTS), (127, PREV), (131, HERE)]:
        stage = (folder / f"stage{q}.txt").read_text()
        cross = (folder / f"cross{q}.txt").read_text()
        if q == 131 and rebuild:
            for src, args, data, expected in [
                (SRC / "stages.cpp", ["31"], None, stage),
                (SRC / "replay_pay.cpp", [], stage, (HERE / "pay131.txt").read_text()),
                (DOZEN / "cross.cpp", ["31"], None, cross),
            ]:
                exe = build(tmp, src)
                assert sp.check_output([exe, *args], input=data, text=True) == expected
        stages += stage
        crosses += cross
    t.PRIMES += (101, 103, 107, 109, 113, 127, 131)
    SPECS[131] = (186183, (), 0, 32)
    data, extra, margin = prepare(stages, crosses, 131)
    assert margin > 0
    with ThreadPoolExecutor(2) as pool:
        tasks = [pool.submit(tables, tmp / k, data, extra, [k]) for k in ("main", "fitted", "late")]
        for job in tasks:
            job.result()
    combined = merge(tmp, (data + extra).encode())
    flags = ["-DPROJECTED"]
    if rectangles:
        flags.append("-DRECTANGLES")
    exe = build(tmp, PREV / "leaf.cpp", *flags)
    with combined.open("rb") as f:
        out = sp.check_output([exe, tmp / "late/late", PREV / "phases.txt"], stdin=f, text=True)
    lines = out.splitlines()
    assert len(lines) == 21
    print(out, end="")
    print("Unresolved diagnostic cases", sum("unresolved" in x for x in lines))


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--rebuild", action="store_true")
    parser.add_argument("--rectangles", action="store_true")
    if not __debug__:
        raise RuntimeError("Enable assertions")
    with TemporaryDirectory() as work:
        opts = parser.parse_args()
        evaluate(Path(work), opts.rebuild, opts.rectangles)
