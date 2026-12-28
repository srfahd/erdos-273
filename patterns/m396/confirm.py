"""Refine the remaining 313T and 353T cases by 352, 448, 396 and 330."""

from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "by112"))
import check as verifier
from full331.audit import audit

core = verifier.core


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired"}
    records = {
        ("353T", "1010Y", "ELL"): ("L", "L", None, False),
        ("353T", "1010Y", "ELS"): ("L", "S", None, False),
    }
    for cut, key, third in (
        ("353T", "1010Y", None),
        ("313T", "1010Y", "S"),
        ("313T", "1111", "L"),
    ):
        for tag, where in [("P", "P"), ("N", "N"), ("I-N", "I")]:
            name = "ES" + (third or "") + "-" + tag
            records[cut, key, name] = ("S", third, where, tag == "I-N")
    records["313T", "1111", "ESL-I-Y"] = ("S", "L", "I", False)
    assert {p.stem for p in here.glob("*.gz")} == {
        f"{cut}-{key}-{name}" for cut, key, name in records
    }
    verifier.start(*map(Path, sys.argv[1:3]))
    gaps, jobs = {}, {}
    tests = special = 0
    widths = set()
    for (cut, key, name), (second, third, location, outside) in records.items():
        p = here / f"{cut}-{key}-{name}.gz"
        cert = json.load(gzip.open(p))
        count = 0
        for row, v in cert:
            if row[0] != "p":
                continue
            count += 1
            req, flag = core.request(cut, row, key)
            special += flag
            if (req, flag) not in jobs:
                jobs[req, flag] = core.compute_price((req, flag))
            z, l, u = row[1:4]
            if z < 2:
                widths.add((z, l, u, key[:4], req[1], len(req[0][0]), True))
        margin = core.check(
            cut,
            key,
            cert,
            jobs,
            verifier.B,
            keep70=True,
            boost=True,
            parity112="E",
            parity352=second,
            parity448=third,
            extra44=True,
            location396=location,
            outside330=outside,
            inside330=name.endswith("-I-Y"),
        )
        assert margin > 0
        gaps[p.stem] = margin
        tests += count
        print(p.stem, count, margin, flush=True)
    print(
        "tests",
        tests,
        "special",
        special,
        "jobs",
        len(jobs),
        "minimum",
        min(gaps, key=gaps.get),
        min(gaps.values()),
    )
    print("sets of widths", len(widths), "all aligned 112")
    for job in sorted(widths):
        audit(*job)
    print("PASS")


if __name__ == "__main__":
    run()
