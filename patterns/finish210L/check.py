"""The last four geometries for 270 with 210 in R0 in orientation 111."""

from concurrent.futures import ProcessPoolExecutor
from itertools import product
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from other210L import check as prev


def manifest():
    for cut in ("333D", "555D", "335T", "333T"):
        for prefix in ("00", "20", "60", "41", "43", "49"):
            if cut != "333T" or prefix not in ("00", "20"):
                yield cut, prefix + "323", prefix + "323"
                continue
            for digits in product("01", "01", "012"):
                suffix = "".join(digits)
                if prefix == "00":
                    file = "00102"
                elif suffix in ("001", "002", "100"):
                    file = "20001"
                elif suffix in ("110", "112"):
                    file = "20110"
                elif suffix == "111":
                    file = "20111"
                elif suffix == "102":
                    file = "20102"
                else:
                    file = "20101"
                yield cut, prefix + suffix, file


def verify(case):
    cut, tag, file = case
    source = here / (cut + "-" + file + ".gz")
    return prev.verify(cut + "-0111", source, tag)


if __name__ == "__main__":
    cases = list(manifest())
    assert len(cases) == 46
    assert {s.stem for s in here.glob("*.gz")} == {c + "-" + f for c, t, f in cases}
    print("case tests base credit total")
    with ProcessPoolExecutor(max_workers=int(sys.argv[3])) as pool:
        for (c, t, f), values in zip(cases, pool.map(verify, cases)):
            print(c + "-" + t, *values, flush=True)
            assert values[-1] > 0, (c, t)
