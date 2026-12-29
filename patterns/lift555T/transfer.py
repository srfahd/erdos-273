"""Signed experiments for the two sets of destinations. These are not exclusions."""
import gzip
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from more198Z import check as core
from fractions import Fraction as Q


def run(word, B):
    labels, _ = json.loads((here.parent / "barrier66/real" / (word + ".json")).read_text())
    zones = {m: rows[0][0] for m, rows in labels if type(m) == int}
    sixty = zones[60]
    assert zones[66] == 1 and sixty == int(word[3])
    assert [zones[m] for m in (198, 270, 330, 126, 210)] == [1, 0, 1, 1, 1]
    assert [zones[m] for m in (100, 150, 250, 28, 40)] == [0] * 5

    def widths(z, q, j, code):
        length = (208 + 240 * (z == 0) + 40 * (q % 2 == 1) + 200 * (q % 4 == 1)
                  + 200 * (z == sixty and q % 2 == 1) + 200 * (z == 0 and j == 0))
        seven = (z == 1) + (q % 2 == 0) + (z == 1 and j % 3 == 0)
        return Q(length, 1000), Q(seven, 7), Q(1 + (z == 1), 11)

    def allowed(m, r, code, at330, cut):
        q = r // 2
        if zones[m] != 3 * (r % 2) + (r % 3 if m % 3 == 0 else 0):
            return False
        if m == 28:
            return q % 2 == 0
        if m == 40:
            return q % 4 == 1
        if m in (60, 100):
            return q % 2 == 1
        return True

    # Here only, the second slot switches the overlap credit in region 0.
    # Both the physical width and the actual address of 60 are supplied above.
    code = (1, 1 - sixty, 1, 1, 0, 0, 0)
    core.factors.cache_clear()
    core.widths, core.allowed = widths, allowed
    for name, path in (
        ("old", here.parent / "more198Z/555T-10J-111.gz"),
        ("trial", here / "trial" / (word + ".gz")),
    ):
        with gzip.open(path) as f:
            cert = json.load(f)
        keys = {core.request(k, code, "555T") for k, v in cert if k[0] == "p"}
        assert all(strip == 0 for _, strip, _ in keys)
        jobs = {k: core.evaluate(k) for k in sorted(keys)}
        n, margin = core.check(code, "555T", (1,), cert, B, jobs)
        print(word, name, n, margin, flush=True)


if __name__ == "__main__":
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    B = core.revised(note, update)
    for word in ("0100100", "0101100"):
        run(word, B)
