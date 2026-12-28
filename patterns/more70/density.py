"""Bounds for the projections of 70 and 420 from 35 geometries."""

from collections import Counter
from fractions import Fraction as Q
import gzip, json
from check import expand, grids, here, leaves

if not __debug__:
    raise RuntimeError("Enable assertions")


def scores():
    root = here.parent / "half70"
    seen = set()
    for folder, file in [
        (root, "replay.txt"),
        (root / "555T", "replay.txt"),
        (here, "full.txt"),
        (here, "rows.txt"),
    ]:
        lines = (folder / file).read_text().splitlines()
        assert lines[-1] == "PASS"
        for row in lines[2 if file == "replay.txt" else 1 : -2]:
            name, v, w, x = row.split()
            assert name not in seen
            seen.add(name)
            if file == "replay.txt":
                with gzip.open(folder / (name + ".gz")) as f:
                    cert = json.load(f)
                m = int(w)
            else:
                cert = expand(folder / file.split(".")[0] / (name + ".gz"))
                m = int(x)
            assert m > 0
            yield name, m, cert
    assert seen == {
        f"{c}-{k}" for c in set(grids()) | {"333T", "555T"} for k in leaves()
    }


def projected():
    metrics = {}
    for name, m, cert in scores():
        totals = Counter()
        W = 0
        for k, v in cert:
            if k[0] != "p":
                continue
            _, z, l, u, i, j, _, _ = k
            W += v
            for q in range(4):
                if q % (2 ** (l - 1)) != u:
                    continue
                factor = Q(v * 10**6, (1000 - i) * (1000 - j))
                totals[420, z, q] += factor
                if z == 0 and l > 1 and q % 2 == 0:
                    totals[70, z, q] += factor
        for modulus, z, h in [(70, 0, 0)] + [
            (420, z, h) for z in (0, 1, 3, 5) for h in range(2)
        ]:
            peak = max(totals[modulus, z, q] for q in (h, h + 2))
            if peak:
                ratio = Q(420 * W * m, 10**15) / peak
                key = modulus, z, h
                if key not in metrics or ratio < metrics[key][0]:
                    metrics[key] = ratio, name
    assert len(metrics) == 9
    for (modulus, z, h), (ratio, name) in sorted(metrics.items()):
        assert 0 < ratio <= 1
        print(
            "label",
            modulus,
            "region",
            z,
            "half",
            h,
            "lower ppm",
            int(ratio * 10**6),
            "at",
            name,
        )
    print("PASS")


if __name__ == "__main__":
    projected()
