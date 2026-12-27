"""Regions, tested labels, and the precise branching claims."""

from pathlib import Path
import gzip, json, itertools

here = Path(__file__).resolve().parent
pairs = [
    (6, 10),
    (6, 66),
    (10, 34),
    (10, 6),
    (10, 3),
    (6, 3),
    (6, 22),
    (6, 30),
    (3, None),
]
split = (30, 42, 22, 66, 60, 70, 88)


def name(a, b):
    return f"{a}-{b if b is not None else 'x'}"


def paths(mode):
    if not __debug__:
        raise RuntimeError("Enable assertions")
    forest = json.load(gzip.open(here / (mode + ".json.gz")))
    for a, b in pairs:
        branches = forest.pop(name(a, b))
        depth = max(map(len, branches))
        assert depth <= len(split)
        alphabets = ["0135" if m % 3 == 0 else "03" for m in split[:depth]]
        if depth and b is not None and b % 2 == 0:
            alphabets[0] = "035"
        used = set()
        for opts in itertools.product(*alphabets):
            text = "".join(opts)
            (path,) = (k for k in branches if text.startswith(k))
            used.add(path)
        assert used == set(branches)
        for k, cert in sorted(branches.items()):
            assert cert
            yield a, b, k, dict(zip(split, map(int, k))), cert
    assert not forest


def changed(mode):
    return {"both": (28, 40), "m28": (28,), "m40": (40,)}[mode]
