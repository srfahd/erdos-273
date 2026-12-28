"""Price 70 again on region zero, keeping the original orders and weights."""

from functools import cache
import gzip
import json

from check import files, here, request, compute_price, S


@cache
def rate(req):
    return compute_price(req)[70]


def run():
    report = (here / "replay.txt").read_text().splitlines()
    assert report[-1] == "PASS"
    margins = {s.split()[0]: int(s.split()[1]) for s in report[1:-2]}
    assert set(margins) == {path.stem for path in files(here)}
    print("case old_floor upper_full upper_even_half upper_odd_half")
    whole = 0
    for path in files(here):
        cut, key = path.stem.split("-")
        weight = 0
        costs = [0, 0, 0]
        with gzip.open(path) as f:
            for k, v in json.load(f):
                if k[0] != "p":
                    continue
                weight += v
                if k[1] == 0:
                    part = 0 if k[2] == 1 else 1 + k[3] % 2
                    req, flag = request(cut, k, key)
                    value = rate((req, flag))
                    if not part:
                        # Keep only strips of binary rank at least two.
                        (widths, j), caps, order, bands = req
                        assert not flag and widths == (128,) * 81 and j == 5
                        inner = (((64,) * 81, j), caps, order, bands)
                        assert rate((inner, False)) == value
                        whole += 1
                    costs[part] += v * value
        f = margins[path.stem]
        # Bound the true margin from above, in the same integer price model.
        both = sum(costs)
        upper = [
            f + 1 - c * 10**15 // (S * weight)
            for c in (both, both - costs[2], both - costs[1])
        ]
        assert max(upper) < 0
        print(path.stem, f, *upper, flush=True)
    print("unchanged after removing binary rank one", whole)


if __name__ == "__main__":
    run()
