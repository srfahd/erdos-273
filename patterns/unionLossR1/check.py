"""Union comparison for geometries missing rows in either large region."""
from functools import cache
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from unionPortfolio import check as portfolio
from agree.confirm import cuts

core, prev = portfolio.core, portfolio.prev
local = {
    "0S": {"111E", "111D", "111C", "110", "000"},
    "1S": {"111E", "111D", "111C", "111A", "110", "000"},
    "330": {"111E", "111D", "111C", "101"},
    "550": {"111E", "111D", "111C", "000"},
    "331B": {"101"},
    "331O": {"111E"},
}


def source(tag, cut):
    key = cut[0] + "S" if cut[0] in "01" else cut
    if tag in local.get(key, set()):
        return here / (key + "-" + tag + ".gz")
    if cut[0] in "01":
        weights = "LSX"
    elif cut in ("330", "550"):
        weights = portfolio.source(tag, 3 * cut[0] + "B")
    elif cut == "551O" and tag in ("111E", "111D"):
        weights = "553O" if tag == "111E" else "555O"
    else:
        weights = portfolio.source(tag, 3 * cut[0] + cut[-1])
    return portfolio.here / (weights + "-" + tag + ".gz")


@cache
def factors(z, level, u, caps, code):
    if z >= 3:
        return prev.zeros, {}, {}
    return prev.n.one(z, level, u, caps, code[7:], lost=code[5 + z])[:3]


def loss(cut):
    columns = core.domain(cut)
    lost = []
    for z in range(2):
        rows, k = columns[z][0]
        assert k == 5 and rows == (128,) * len(rows)
        lost.append(81 - len(rows))
    assert min(lost) >= 0 and 0 < sum(lost) <= 4
    return tuple(lost)


def code_for(tag, cut):
    branch = " ABCDE".index(tag[3:] or " ")
    return (1, 0, 1, 1, 0, *loss(cut), *map(int, tag[:3]), branch)


def verify(tag, cut, B):
    code = code_for(tag, cut)
    with gzip.open(source(tag, cut)) as stream:
        cert = json.load(stream)
    keys = {prev.query(k, code, cut) for k, v in cert if k[0] == "p"}
    jobs = {k: portfolio.price(k) for k in keys}
    return core.check(code, cut, None, cert, B, jobs)


def install():
    portfolio.install()
    core.factors = factors


lost = sorted(c for c in cuts() if any(len(core.domain(c)[z][0][0]) < 81 for z in (0, 1)))
assert len(lost) == 16

if __name__ == "__main__":
    assert sys.argv[3:] in (["--signed"], ["--fast"])
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    B = core.revised(note, update)
    install()
    used = {source(t, c) for t in prev.names for c in lost}
    assert {p for p in used if p.parent == here} == set(here.glob("*.gz"))
    print("case cut lost0 lost1 weights tests margin", flush=True)
    for tag in prev.names:
        for cut in lost:
            tests, margin = verify(tag, cut, B)
            print(tag, cut, *loss(cut), source(tag, cut).stem, tests, margin, flush=True)
            assert margin > 0
        portfolio.price.cache_clear()
