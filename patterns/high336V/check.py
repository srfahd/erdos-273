"""When 270 lies with 42, exclude 336 in the progression of 30."""

from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from meet180V.check import (
    allowed as initial, base, cell, choices, code_for, core, cut, envelope,
    install, position, prev, price, raw, request, weighted3,
)

tags = ("012-3-8E009", "013-3-8E009")


def certificates():
    return base.certificates(here, tags)


def allowed(tag, m, r, code, u, c):
    if m == 240:
        return r % 6 == 0
    if m == 336:
        return r % 12 == 0
    return initial(tag, m, r, code, u, c)


def run(tag, cert, bounds):
    code = code_for(tag)
    core.allowed = lambda m, r, x, u, c: allowed(tag, m, r, x, u, c)
    keys = [(k, v) for k, v in cert if k[0] == "p"]
    req = [request(k, code, cut) for k, _ in keys]
    jobs = {r: price(r) for r in set(req)}
    count, val = core.check(code, cut, None, cert, bounds, jobs)
    weight = sum(v for k, v in keys)
    credit = sum(
        v * envelope(z, l, u, (d, e, f), code)[3]
        for (_, z, l, u, d, e, f, order), v in keys
    )
    extra = credit * 10**15 // weight
    grouped = sum(
        210 not in missing and base.paired(job[1][1])
        for _, (missing, depth, job) in req
    )
    return tag, count, grouped, val, extra, val + extra


if __name__ == "__main__":
    assert sys.argv[3:] in (["--fast"], ["--signed"])
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    install()
    bounds = core.revised(note, update)
    cert = certificates()
    print("case tests grouped base credit margin")
    for tag in tags:
        row = run(tag, cert[tag], bounds)
        print(*row, flush=True)
        assert row[-1] > 0
