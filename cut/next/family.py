"""Pay the terms above the projected prefix for the two-valuation family."""

import subprocess as sp
from fractions import Fraction
from pathlib import Path
from tempfile import TemporaryDirectory

from cut.tail import HERE, WEIGHTS, build, run, upper


def verify(last, row, budget):
    if not __debug__:
        raise RuntimeError("Enable assertions")
    with TemporaryDirectory() as work:
        costs = {}
        for source in (
            HERE / "quotients.cpp",
            HERE / "smooth.cpp",
            Path(__file__).resolve().parents[1] / "wheel17.cpp",
            WEIGHTS / "local.cpp",
        ):
            exe = build(Path(work), source)
            costs[source.stem] = sp.check_output([exe], text=True)
    assert costs["local"] == (WEIGHTS.parent / "checks/weights-local.txt").read_text()
    fees = run(costs["smooth"], costs["quotients"], *row, costs["wheel17"], last=last)
    print("depth k r X l finite far large powers total (upper units 1e-15)")
    print(*row, *(upper(c) for c in fees), upper(sum(fees)))
    assert Fraction(upper(sum(fees)), 10**15) < budget
    print("PASS exterior", last)


if __name__ == "__main__":
    verify(127, (2, 126, 239, 5 * 10**11, 160), Fraction(54556525, 10**12))
