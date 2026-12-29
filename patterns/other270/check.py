"""Use the joint ninths with other cuts of the free grid."""

from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from last270 import check as prev

core = prev.core
cuts = ("333T", "333D", "555D", "335T", "553T", "330", "550")


def allowed(m, r, code, unused, cut):
    if cut.endswith("D") and m == 256:
        return r % 2 == 0
    return prev.allowed(m, r)


def run(cut, B):
    with gzip.open(here / (cut + ".gz")) as stream:
        cert = json.load(stream)
    keys = {core.request(k, prev.code, cut) for k, v in cert if k[0] == "p"}
    assert all(strip == 0 for _, strip, _ in keys)
    jobs = {k: core.evaluate(k) for k in sorted(keys)}
    n, margin = core.check(prev.code, cut, None, cert, B, jobs)
    print(cut, n, margin, flush=True)
    assert margin > 0


if __name__ == "__main__":
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    B = core.revised(note, update)
    prev.install()
    core.allowed = allowed
    print("cut tests margin")
    for cut in cuts:
        run(cut, B)
    print("PASS")
