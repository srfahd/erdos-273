"""Verify the remaining E cases in 550T with keys 1102 and 1110Y."""

from itertools import product
from collections import Counter
from pathlib import Path
from functools import cache
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "fine70"))
from replay import core, verifier, corrected, independent, mixed, A, audit
from mark import Mark, audit as physical_audit


@cache
def even_half(req, whole):
    # On a whole test 70 has only half its binary support. Remove it
    # completely on an odd test, using depth A+1 beyond every rank.
    assert mixed[70] == (1, 0, 1, 1, 0)
    labels = {**mixed, 70: (2 if whole else A + 1, 0, 1, 1, 0)}
    if "--fast" not in sys.argv:
        return independent(req, labels)
    from all270 import signed

    original = signed.mixed
    assert original == mixed
    try:
        signed.mixed = labels
        prices = signed.task(req)
    finally:
        signed.mixed = original
    if "--cross" in sys.argv:
        assert prices == independent(req, labels)
    return prices


def price(req, flag, pos, mode):
    z, l, u = pos
    if mode == "G" and z == 0 and (l == 1 or u % 2 == 1):
        assert not flag
        return even_half(req, l == 1)
    if mode == "J":
        return corrected(req, flag, "G150", pos, vertical=True)
    return core.compute_price((req, flag))


def leaves():
    for key in ("1102", "1110Y"):
        yield key, "E", "H", None, here / "H" / f"550T-{key}-A.gz"
    for letter in "LS":
        for mode, flags in (("G", "E" + letter + "L"), ("J", "E" + letter)):
            yield "1102", flags, mode, None, here / mode / f"550T-1102-{flags}.gz"
    for kind in (1, 3):
        mode = "Q" + str(kind)
        for a, b in product("LS", repeat=2):
            f = "E" + a + b
            if b == "S" or (kind == 1 and a == "L"):
                yield "1110Y", f, mode, None, here / mode / (f + ".gz")
                continue
            for z, h, t in [(3, 0, 0), *product(range(2), repeat=3)]:
                suffix = ""
                if z == 3:
                    suffix = "-S"
                elif kind == 3:
                    if z == 1 and h == 1:
                        suffix = "-11" + str(t if a == "S" else 0)
                    if z == h == 0 and a == "S":
                        suffix = "-00" + str(t)
                path = here / mode / (f + suffix + ".gz")
                if kind == 3 and f == "ESL" and z == h == t == 0:
                    for region, octant in [(3, -1), *product(range(2), range(5))]:
                        yield "1110Y", f, mode, Mark(
                            octant, z, h, t, kind, region
                        ), path
                else:
                    yield "1110Y", f, mode, Mark(-1, z, h, t, kind), path


def included(b, z, h, t, w, r):
    def address(m, d, q):
        return next(
            x
            for x in range(m)
            if x % 3 == d % 3 and x % (m // 3) == (2 * q + int(d >= 3)) % (m // 3)
        )

    if b is None:
        return True
    s = r if r < 5 else r - 4
    return (
        b.admitted(180, address(12, z, h), z)
        and (z >= 3 or b.third == min(t, 1))
        and b.admitted(240, address(24, w, s), w)
        and (b.octant < 0 or b.octant == s)
    )


def verify_partition(plan):
    assert set(here.glob("[HGJQ]*/*.gz")) == {p for *_, p in plan}
    count = 0
    for key, a, b, mode in product(
        ("1102", "1110Y"), "LS", "LS", ("H", "G", "J", "Q1", "Q3")
    ):
        if key == "1102" and (b == "S" or mode.startswith("Q")):
            continue
        if key == "1110Y" and mode in ("G", "J"):
            continue
        parts = [
            mark
            for k, f, t, mark, _ in plan
            if k == key and t == mode and ("E" + a + b).startswith(f)
        ]
        for args in product((0, 1, 3, 5), range(2), range(3), (0, 1, 3, 5), range(8)):
            assert sum(included(mark, *args) for mark in parts) == 1
            count += 1
    print("addresses", count)


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    verifier.start(*map(Path, sys.argv[1:3]))
    plan = list(leaves())
    verify_partition(plan)
    tests = double = 0
    widths = set()
    extra = set()
    margins = []
    for key, f, mode, b, path in plan:
        cert = json.load(gzip.open(path))
        prices = {}
        count = 0
        for row, v in cert:
            if row[0] != "p":
                continue
            req, flag = core.request("550T", row, key, physical=b)
            pos = z, l, u = tuple(row[1:4])
            count += 1
            double += flag
            if z < 2:
                n = len(req[0][0])
                assert n == 80 + z
                if b is None:
                    widths.add((z, l, u, key[:4], req[1], n, True))
                else:
                    extra.add((b, z, l, u, req[1], n))
            costs = price(req, flag, pos, mode)
            if (req, flag) in prices:
                assert prices[req, flag] == costs
            prices[req, flag] = costs
        _, second, third = tuple(f.ljust(3, "A"))
        short = None if b is not None else {"H": "H1", "Q1": "Q1", "Q3": "Q3"}.get(mode)
        margin = core.check(
            "550T",
            key,
            cert,
            prices,
            verifier.B,
            keep70=True,
            boost=True,
            parity112="E",
            parity352=None if second == "A" else second,
            parity448=None if third == "A" else third,
            tail_grid=True,
            physical=b,
            short_row=short,
        )
        assert count and margin > 0
        margins.append(margin)
        tests += count
        code = (
            "-"
            if b is None
            else f"{b.region}{b.half}{b.third}/{b.region240}/{b.octant}"
        )
        print(key, f, mode, code, path.stem, count, margin, flush=True)
    for job in widths:
        audit(*job)
    for job in extra:
        physical_audit(*job)
    print("comparisons", len(margins), "tests", tests, "double events", double)
    print(
        "ordinary widths",
        len(widths),
        "marked widths",
        len(extra),
        "minimum",
        min(margins),
    )
    print("PASS")


if __name__ == "__main__":
    run()
