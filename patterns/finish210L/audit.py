"""Index all final files across the six comparisons and recompute the last credits."""

from collections import Counter
from itertools import product
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from finish210L import check as verify
from agree.confirm import cuts
from ninth555T import audit as previous


def index():
    # Index the branches independently of the verifier's file selection.
    all_cases = set(product(cuts(), range(2), range(8)))
    parts = {}
    files = 0

    def stems(name):
        nonlocal files
        names = {p.stem for p in (here.parent / name).glob("*.gz")}
        files += len(names)
        return names

    def register(cases, name):
        for case in cases:
            assert case in all_cases and case not in parts, case
            parts[case] = name

    assert len(stems("ninth555T")) == 17
    register([("555T", 0, 7)], "ninth555T")
    assert stems("last270") == {"111"}
    register([("555T", 1, 7)], "last270")
    for s in stems("end270L"):
        register([("555T", int(s[0]), int(s[1:], 2))], "end270L")
    for cut in stems("other270"):
        register([(cut, 1, 7)], "other270")
    for name in stems("other210L"):
        cut, tag = name.split("-")
        choices = range(2) if tag[0] == "J" else [int(tag[0])]
        register([(cut, r, int(tag[1:], 2)) for r in choices], "other210L")
    for cut in {s.split("-")[0] for s in stems("finish210L")}:
        register([(cut, 0, 7)], "finish210L")
    assert set(parts) == all_cases and len(parts) == 560
    print("files", files, "cases", len(parts), sorted(Counter(parts.values()).items()))


def main():
    index()
    raw = Counter()
    for cut in ("333T", "335T", "333D", "555D"):
        assert [len(previous.check.core.domain(cut)[z][0][0]) for z in (0, 1)] == [81, 81]
        for (pair, a, h, t, k), count in previous.addresses().items():
            detailed = cut == "333T" and pair in ("00", "20")
            suffix = f"{a}{h}{t}" if detailed else "323"
            raw[cut + "-" + pair + suffix] += count
    names = {c + "-" + t: c + "-" + file for c, t, file in verify.manifest()}
    assert set(names) == set(raw) and len(names) == len(list(verify.manifest())) == 46
    assert sum(raw.values()) == 4 * 5832
    files = {f.stem: json.load(gzip.open(f)) for f in here.glob("*.gz")}
    assert set(files) == set(names.values()) and len(files) == 28
    previous.here = here
    reports = [previous.transcript(mode) for mode in ("fast", "signed")]
    assert all(set(r) == set(raw) for r in reports)
    totals = Counter()
    for name, file in names.items():
        cut, tag = name.split("-")
        previous.locations(tag)
        record = previous.measure(tag, files[file])
        assert all(r[name][:2] == record for r in reports)
        totals.update(key[0] for key, v in files[file])
    print("addresses", sum(raw.values()), "files", len(files), "evaluations", len(raw))
    print("evaluated", sorted(totals.items()))
    print("minimum", *(min(x[2] for x in r.values()) for r in reports))
    print("PASS")


if __name__ == "__main__":
    main()
