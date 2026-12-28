"""Finite conditional search on the representative (10,6)."""

from pathlib import Path
from itertools import product
import sys, gzip, json

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from choice389.check import Replay, core, update
from high389 import prices


def run():
    assert update is not None
    core.K, core.E = prices.table(update, core)
    P = Replay(10, 6)
    files = sorted(here.glob("k_*.json.gz"))
    names = {path.name.split(".")[0][2:] for path in files}
    tests = shapes = 0
    values = []
    for path in files:
        tag = path.name.split(".")[0][2:]
        cert = json.load(gzip.open(path))
        fixed = {10: 0, 40: 0, 28: 3}
        fixed.update(zip((30, 42, 22, 66, 60), map(int, tag)))
        assert all(k[0] in ("H", "p") for k, v in cert)
        n, s, c = P.test(cert, fixed)
        values.append(c)
        tests += n
        shapes += s
        print(tag, n, s, c, flush=True)
    open_paths = []
    used = set()
    for path in map("".join, product("035", "0135", "03", "0135", "0135")):
        matches = [k for k in names if path.startswith(k)]
        assert len(matches) <= 1
        used.update(matches)
        if not matches:
            open_paths.append(path)
    print("open", open_paths)
    print("tests, shapes, minimum", tests, shapes, min(values))
    assert open_paths == ["01010", "01011"] and used == names
    print("PASS")


if __name__ == "__main__":
    run()
