"""Cell counts from the 330D and 550D budgets for 256."""

from collections import Counter
from fractions import Fraction as Q
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

root = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(root), str(root / "fine70")]
from short import files as refinements, price
from extend355.confirm import files, core, verifier, decode, shapes

N = 256 * 243


def compare(path):
    cut, key, flags = decode(path)
    branch = path.parent.name
    assert cut in ("330D", "550D")
    assert branch == cut or (
        branch in ("H0", "G150", "G270", "H1", "Q1", "Q3") and flags[0] == "E"
    )
    with gzip.open(path) as f:
        cert = json.load(f)
    W, L = Counter(), Counter()
    jobs = {}
    for k, v in cert:
        if k[0] != "p":
            continue
        z, l, u = pos = tuple(k[1:4])
        W[z] += v
        req, flag = core.request(cut, k, key)
        rates = price(req, flag, branch, pos)
        assert jobs.setdefault((req, flag), rates) == rates
        if z > 1:
            assert (z in (3, 5)) and (l, u) == (1, 0)
            continue
        shape, fees = core.geometry(cut, z, l, u)
        _, pure = core.weights(
            z,
            l,
            u,
            key[:4],
            req[1],
            len(shape[0]),
            keep70=True,
            boost=True,
            align112=flags[0] == "E",
        )
        L[pos] += v * fees[256] * pure[4, True]
    margin = core.check(
        cut,
        key,
        cert,
        jobs,
        verifier.B,
        keep70=True,
        boost=True,
        parity112=flags[0],
        parity352=flags[1],
        parity448=flags[2],
        short_row=branch if branch[0] in "HQ" else None,
        tail_grid=True,
    )
    assert set(W) == {0, 1, 3, 5} and margin > 0
    # Reconstruct the single large-parity price used in core.low.
    charge = (
        max(sum(L[p] for p in core.positions(8, r)) for r in range(0, 8, 2)) / core.S
    )
    assert isinstance(charge, Q)
    gap = Q(margin * sum(W.values()), 10**15)
    budget = N * (gap + charge)
    x = int(cut[0])
    return (
        budget / max(W[3], W[5]),
        (budget - 48 * W[x]) / max(W[0], W[1]),
        N * gap / W[x],
    )


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    assert "--cross" not in sys.argv or "--fast" in sys.argv
    verifier.start(*map(Path, sys.argv[1:3]))
    print("grid files lower bounds times 1000 for joint, 256 odd, 486 with 256 odd")
    for grid, count in (("330D", 45), ("550D", 42)):
        shapes(grid)
        paths = files(grid) + [p for p in refinements() if p.stem.startswith(grid)]
        assert len(paths) == count
        minima = [min(col) for col in zip(*(compare(p) for p in paths))]
        assert all(m > k for m, k in zip(minima, (71, 15, 2)))
        print(grid, count, *(int(m * 1000) for m in minima), flush=True)
    print("PASS")


if __name__ == "__main__":
    run()
