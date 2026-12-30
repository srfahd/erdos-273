"""Check grouped requests with 210 throughout region 1, one process per table."""
from collections import Counter
import gzip
from importlib import import_module
import json
from pathlib import Path
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
tables = ("anchor02", "halves02", "even600", "place02", "left270", "close02",
          "mirror02", "mirror88", "place111", "first270", "close111")


def audit(name):
    sys.path.insert(0, str(here.parent))
    check = import_module(name + ".check")
    from anchor02.check import certificates
    from fourTwo import check as base
    from together.prefix import direct, split
    from together.price import paired

    check.install()
    if (check.here / "weights.gz").exists():
        weights = certificates(check.here, check.tags)
    else:
        weights = {tag: json.load(gzip.open(check.here / (tag + ".gz")))
                   for tag in check.tags}

    uses = Counter()
    seen = set()
    sample = {}
    counts = {}
    split_prices = 0
    for tag in check.tags:
        code = check.code_for(tag)
        assert code[-1] == (0, 1, 2, 3)
        regional = grouped = 0
        for key, weight in weights[tag]:
            if key[0] != "p":
                continue
            regional += 1
            _, z, level, u, d, e, f, order = key
            req = base.request(key, code, check.cut)
            absent, depths, job = req
            active = 210 not in absent and paired(job[1][1])
            assert active == (z == 1 and 7 * (1000 - e) >= 2000)
            if not active:
                continue
            grouped += 1
            uses[level] += 1
            hits = [t % 4 in code[-1] for t in range(u, 8, 2**(level - 1))]
            assert 1 <= level <= 4 and len(hits) == 2**(4 - level) and all(hits)
            assert absent == (150,) and depths == ((1,) if level == 1 else (2,))
            # All ranks on this strip must have both labels. The split uses
            # the physical count of eighths instead of the assigned depth.
            key = req, len(hits)
            if key in seen:
                continue
            seen.add(key)
            diffs = split(*key)
            assert diffs == {0: len(order)}
            split_prices += diffs[0]
            # Every distinct depth-one request and a representative of
            # every other test depth go through Python prefix integration.
            sample.setdefault((level, req if level == 1 else None), req)
        counts[tag] = (regional, grouped)
    for mode in ("fast", "signed"):
        rows = (check.here / (mode + ".txt")).read_text().splitlines()[1:]
        assert [row.split()[0] for row in rows] == list(check.tags)
        for row in rows:
            tag, regional, grouped, *_ = row.split()
            assert counts[tag] == (int(regional), int(grouped))

    direct_prices = 0
    for req in sample.values():
        diffs = direct(req)
        assert diffs == {0: len(req[2][2])}
        direct_prices += diffs[0]
    return [len(weights), *[uses[t] for t in range(1, 5)], len(seen), split_prices,
            sum(level == 1 for level, req in sample), len(sample), direct_prices]


def main(tables=tables, script=__file__):
    if len(sys.argv) > 1:
        assert len(sys.argv) == 2 and sys.argv[1] in tables
        print(*audit(sys.argv[1]))
        return
    print("table cases depth1 depth2 depth3 depth4 distinct split_prices direct1 direct direct_prices")
    sums = [0] * 10
    for name in tables:
        output = subprocess.check_output([sys.executable, "-B", script, name], text=True)
        values = list(map(int, output.split()))
        sums = [x + y for x, y in zip(sums, values, strict=True)]
        print(name, *values, flush=True)
    print("total", *sums)
    print("grouped", sum(sums[1:5]))
    print("PASS")


if __name__ == "__main__":
    main()
