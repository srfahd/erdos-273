"""Check the inventory against the six exact transcripts, including repeated uses."""

from pathlib import Path
import gzip
import json

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent


def read(name, files):
    lines = (here / (name + ".txt")).read_text().splitlines()
    n, tag = lines[0].split()
    assert tag == "orders" and int(n) > 0
    rows = [line.split() for line in lines[1:-1]]
    assert len(rows) == len(files)
    assert {k: int(t) for k, t, _ in rows} == files
    margins = {k: int(m) for k, _, m in rows}
    assert lines[-1] == f"PASS {len(files)} {sum(files.values())} {min(margins.values())}"
    return n, margins


def main():
    for stage in ("frontier0000", "digit0000", "join0000", "overlap0000",
                  "chain270Z", "lifts396Z", "both28Z", "merge112Z"):
        assert (here.parent / stage / "audit.txt").read_text().splitlines()[-1] == "PASS"
    assert (here.parent / "overlap0000/quarter.txt").read_text().splitlines()[-1] == "PASS"
    for extra in ("inventory", "widths", "retained_audit"):
        assert (here / (extra + ".txt")).read_text().split()[-1] == "PASS"
    tests = {}
    for path in sorted(here.glob("*.gz")):
        with gzip.open(path) as f:
            tests[path.stem] = sum(k[0] == "p" for k, _ in json.load(f))
    seen = set()
    print("prefix files tests orders minima least_case")
    for p in ("000", "010", "10"):
        files = {k: n for k, n in tests.items() if k.split("-")[1].startswith(p)}
        assert not seen.intersection(files)
        seen.update(files)
        n, a = read("replay" + p, files)
        m, b = read("confirm" + p, files)
        assert n == m and all(0 < a[k] <= b[k] <= a[k] + 4 for k in files)
        print(p, len(files), sum(files.values()), n, min(a.values()), min(b.values()),
              min(a, key=a.get))
    assert seen == set(tests) and len(seen) == 570
    print("total", len(tests), sum(tests.values()))
    print("0100000 remaining 0")
    print("PASS")


if __name__ == "__main__":
    main()
