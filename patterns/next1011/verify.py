"""Replay the 1011 multipliers from F and S with half E at 112."""

from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root))
from bothD.confirm import core, verifier, decode, shapes


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired"}
    verifier.start(*map(Path, sys.argv[1:3]))
    results = []
    for g in ("330T", "331T", "333T", "335T", "551T", "553T", "555T", "333D", "555D"):
        folder = root / ("bothD" if g.endswith("D") else "allT") / g
        shapes(g)
        for path in sorted(folder.glob(g + "-1011-*.gz")):
            grid, key, (a, b, c) = decode(path)
            assert grid == g and key == "1011" and a in ("F", "S")
            cert = json.load(gzip.open(path))
            jobs = {}
            weight = 0
            for row, v in cert:
                if row[0] != "p":
                    continue
                pair = core.request(g, row, key)
                jobs[pair] = core.compute_price(pair)
                weight += v
            assert weight > 0

            def check(h):
                try:
                    return core.check(
                        g,
                        key,
                        cert,
                        jobs,
                        verifier.B,
                        keep70=True,
                        boost=True,
                        parity112=h,
                        parity352=b,
                        parity448=c,
                        extra44=g[2] != "0",
                        tail_grid=True,
                    )
                except AssertionError as error:
                    ((label, gap),) = error.args
                    assert label == key and gap <= 0
                    return gap * 10**15 // weight

            before, after = check(a), check("E")
            assert before > 0
            results.append((after, g))
            print(path.stem, before, after, flush=True)
    assert len(results) == 23
    print(
        "files",
        len(results),
        "positive",
        sum(m > 0 for m, g in results),
        "maximum",
        max(results)[0],
    )
    print("PASS")


if __name__ == "__main__":
    run()
