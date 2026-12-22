"""Reproduce the first unresolved extension of a given 16-class prefix at 97.

Diagnostic only. This is not a candidate cover or a lower bound on its cost.
"""

import subprocess as sp
from fractions import Fraction
from pathlib import Path
from tempfile import TemporaryDirectory

from .check import ROOT, SRC, build, compute, expanded, t, transfers

PATH = (0, 1, 1, 6, 2, 3, 5, 2, 17, 47, 1, 21, 23, 14, 101, 81)


def probe(tmp, stages):
    t.LIMIT = 97
    raw, credit, tags, weights = t.tables(stages)
    data = t.encode(credit, tags, weights)
    initial = data + transfers(stages, t.H)
    final = data + expanded(stages, t.H, 6000, 37, 700)
    # Restrict the prefix generator, preserving all its existing tests.
    source = (SRC / "replay.cpp").read_text()
    match = "if (!canonical(depth, a))"
    assert source.count(match) == 1
    source = source.replace(
        match,
        "constexpr int target[R]={"
        + ",".join(map(str, PATH))
        + "};\n    if (a!=target[depth] || !canonical(depth, a))",
    )
    target = tmp / "probe.cpp"
    target.write_text(source)
    early = build(tmp, target, "-DBRANCH_TRANSFERS", "-I", SRC)
    result = sp.check_output(
        [early, "0", "1"], input=initial, text=True, stderr=sp.PIPE
    )
    assert len(result.splitlines()) == 1 and tuple(map(int, result.split()[4:])) == PATH
    leaf = tmp / "leaf"
    leaf.write_text(result)
    # Print the deficit at the first open grandchild. The run has a single root.
    match = "<< chosen[1] << endl;"
    source = (ROOT / "verify.cpp").read_text()
    assert source.count(match) == 1
    target = tmp / "diagnostic.cpp"
    target.write_text(
        source.replace(match, '<< chosen[1] << " " << limits[2] << endl;')
    )
    verify = build(tmp, target, "-I", ROOT)
    run = sp.run(
        [verify, leaf, "1"], text=True, input=final, stdout=sp.PIPE, check=False
    )
    assert run.returncode == 1
    child = run.stdout.splitlines()[0].split()
    assert len(child) == 23 and list(map(int, child[-3:-1])) == [15, 53]
    gap = Fraction(int(child[-1]), 100 * t.H)
    assert gap > 1 + t.TARGET - raw
    print("phases", *child[4:-1])
    print("deficit", gap, float(gap))
    print("threshold slack", float(1 + t.TARGET - raw))


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    with TemporaryDirectory() as work:
        tmp = Path(work)
        stages = compute(tmp)
        last = sp.check_output([tmp / "stages", "24"], text=True)
        sp.run([tmp / "replay_pay"], input=last, text=True, check=True, stdout=sp.PIPE)
        probe(tmp, stages + last)


if __name__ == "__main__":
    main()
