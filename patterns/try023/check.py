"""Evaluate diagnostic weight lists for three and four witnessing quarters."""
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from anchor02 import check as base

tags = tuple(f"{bits}-{key}" for bits in ("101", "111")
             for key in ("even250", "even270", "out330", "even420",
                         "even420q0", "even420q1", "even420q3"))
prev, cut = base.prev, base.cut


def code_for(tag):
    code = prev.code_for(tag[:3] + "-023-0123")
    q = int(tag[-1]) if "q" in tag else 4
    return code[:-2] + (q,) + code[-2:]


def allowed(tag, m, r, code, u, c):
    if m == int(tag.split("q")[0][-3:]):
        return r % 6 != 4 if m == 330 else r % 2 == 1
    if m == 88 and code[-3] < 4:
        return r % 8 == 2*code[-3]
    return prev.allowed(m, r, code[:-3] + code[-2:], u, c)


def position(z, t, j, k, params):
    L, b, (c, e) = prev.position(z, t, j, k, params[:3] + params[-2:])
    return L, b, (c + int(t % 4 == params[3]), e)


def install():
    base.install()
    base.six.positions = position


def run():
    assert sys.argv[3:] in (["--fast"], ["--signed"])
    note, update = map(Path, sys.argv[1:3])
    base.core.tables(note)
    install()
    bounds = base.core.revised(note, update)
    weights = base.certificates(here, tags)
    print("case tests grouped base credit margin")
    for tag in tags:
        code = code_for(tag)
        for key, w in weights[tag]:
            if key[0] != "p":
                continue
            _, z, level, u, *_ = key
            absent, depths, _ = prev.request(key, code, cut)
            eighths = range(u, 8, 2**(level - 1))
            length = sum(z == 1 or (z == 0 and t % 4 != 1) for t in eighths)
            assert {150,210} - set(absent) == ({(150,210)[z]} if length else set())
            if length:
                assert sum(min(len(eighths),2**(4-d)) for d in depths) == length*len(depths)
                assert (depths == (1,2)) == (z == 0 and level == 1)
        row = base.run(tag, weights[tag], bounds, code, allowed)
        print(*row, flush=True)
        assert row[-1] > 0 if "q" in tag else row[-1] < 0


if __name__ == "__main__":
    run()
