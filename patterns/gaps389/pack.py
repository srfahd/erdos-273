"""Assemble the three search forests and relabel replacement slots for replay."""

from paths389 import pairs, name, changed
import gzip, json, sys
from pathlib import Path


def load(tag):
    return json.load(gzip.open(Path(sys.argv[1]) / (tag + ".gz")))


def build(mode, p):
    if mode == "both":
        tree = load("two" + p)
        if p == "3-x":
            assert not tree.pop("010")
            tree.update(load("twoend3-x-010"))
    else:
        n = mode[1:]
        tree = load("all" + p)
        if p in ("3-x", "6-22", "6-30"):
            for prefix in (["00", "01"] if p == "3-x" else ["01"]):
                for k in list(tree):
                    if k.startswith(prefix):
                        del tree[k]
                tree.update(load("x" + n + "-" + p + "-" + prefix))
            if not tree.get("0101", True):
                tree.pop("0101")
                tree.update(load("d" + n + "-" + p + "-0101"))
    slots = changed(mode)
    rename = dict(zip((1000001, 1000004), slots))
    for cert in tree.values():
        assert cert
        for key, v in cert:
            if key[0] == "p":
                order = key[-1]
                assert set(rename) <= set(order)
                key[-1] = [rename.get(m, m) for m in order if m not in slots]
                assert len(set(key[-1])) == len(key[-1]) == 517
    return tree


for mode in ("both", "m28", "m40"):
    forest = {name(a, b): build(mode, name(a, b)) for a, b in pairs}
    data = json.dumps(forest, separators=(",", ":")).encode()
    (Path(sys.argv[2]) / (mode + ".json.gz")).write_bytes(gzip.compress(data, mtime=0))
