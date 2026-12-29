"""270 in a large region when 40 and 60 are opposite 28 and 100 is not."""

from pathlib import Path
from itertools import product
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from extend355.confirm import core, verifier, shapes, audit

grids = ("330T", "331T", "333D", "333T", "335T", "551T", "553T", "555D", "555T")


def cases(g):
    yield "1100N", "LS"
    if g in ("333T", "555T"):
        yield "1101N", "LS"
        if g == "333T":
            for b in "LS":
                yield "1101Y", b
        else:
            yield "1101Y", "LS"
    else:
        yield "1101", "LS"


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired"}
    verifier.start(*map(Path, sys.argv[1:3]))
    paths, checked, results, widths = set(), set(), [], set()
    tests = double = 0
    for g in grids:
        shapes(g)
        jobs = {}
        for key, bs in cases(g):
            suffix = "-" + bs if len(bs) == 1 else ""
            path = here / f"{g}-{key}{suffix}.gz"
            paths.add(path)
            cert = json.load(gzip.open(path))
            for row, v in cert:
                if row[0] != "p":
                    continue
                pair = core.request(g, row, key)
                if pair not in jobs:
                    jobs[pair] = core.compute_price(pair)
                tests += 1
                double += pair[1]
                z, l, u = row[1:4]
                if z < 2 and key[:4] == "1101":
                    req = pair[0]
                    widths.add((z, l, u, key[:4], req[1], len(req[0][0])))
            b = bs if len(bs) == 1 else None
            value = core.check(
                g,
                key,
                cert,
                jobs,
                verifier.B,
                keep70=True,
                boost=True,
                parity112="E",
                parity352=b,
                tail_grid=True,
            )
            assert value > 0
            print(g, key, "E" + (b or "A") + "A", value, flush=True)
            results.append(value)
            for zone, digit in product("NY" if len(key) == 4 else key[-1], bs):
                cell = (g, key[3] + zone, digit)
                assert cell not in checked
                checked.add(cell)
    assert checked == set(product(grids, ("0N", "1N", "1Y"), "LS"))
    assert paths == set(here.glob("*.gz")) and len(paths) == 21 and len(results) == 21
    for job in sorted(widths):
        audit(*job, align112=True)
    print(
        "files",
        len(paths),
        "comparisons",
        len(results),
        "tests",
        tests,
        "double events",
        double,
        "widths",
        len(widths),
        "minimum",
        min(results),
    )
    print("PASS")


if __name__ == "__main__":
    run()
