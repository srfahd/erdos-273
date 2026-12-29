"""Both 60 and 180 over the common digit in the three 000 cases."""

from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "double1111"))
from verify import core, verifier, audit, Fixed
from extend355.confirm import shapes

sys.path.insert(0, str(here.parent / "pairs550"))
import finish


def prices(req, flag, pos):
    z, l, u = pos
    first = finish.price(req, flag, pos, "G")
    if z or u % 2:
        return first
    assert not flag and len(req[0][0]) == 81
    assert finish.mixed[70] == (1, 0, 1, 1, 0)
    labels = {**finish.mixed, 70: (2 if l == 1 else 1, 2, 1, 1, 0)}
    if "--fast" in sys.argv:
        from all270 import signed

        old = signed.mixed
        assert old == finish.mixed
        try:
            signed.mixed = labels
            second = signed.task(req)
        finally:
            signed.mixed = old
        if "--cross" in sys.argv:
            assert second == finish.independent(req, labels)
    else:
        second = finish.independent(req, labels)
    assert first.keys() == second.keys()
    return {m: (v + second[m] + 1) // 2 for m, v in first.items()}


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    if "--cross" in sys.argv:
        assert "--fast" in sys.argv
    assert core is finish.core
    verifier.start(*map(Path, sys.argv[1:3]))
    shapes("333D")
    b = Fixed(-1, 0, 0, 0)
    widths = set()
    for flags in ("ELL", "ESL", "ESS"):
        cert = json.load(gzip.open(here / f"J-{flags}-00.gz"))
        jobs = {}
        count = double = 0
        for row, v in cert:
            if row[0] != "p":
                continue
            req, flag = job = core.request("333D", row, "1111", physical=b)
            z, l, u = pos = tuple(row[1:4])
            if z < 2:
                n = len(req[0][0])
                assert n == 81
                widths.add((b, z, l, u, req[1], n))
            rates = prices(req, flag, pos)
            assert jobs.setdefault(job, rates) == rates
            count += 1
            double += flag
        margin = core.check(
            "333D",
            "1111",
            cert,
            jobs,
            verifier.B,
            keep70=True,
            boost=True,
            parity112="E",
            parity352=flags[1],
            parity448=flags[2],
            physical=b,
            tail_grid=True,
        )
        assert count and margin > 0
        print(flags, "000", margin, count, double, flush=True)
    for job in widths:
        audit(*job)
    print("PASS")


if __name__ == "__main__":
    run()
