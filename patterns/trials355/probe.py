"""Replay failed comparisons with and without the restriction on the digit of 270."""

from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "fine70"))
from replay import core, verifier, corrected
from short import price


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired"}
    verifier.start(*map(Path, sys.argv[1:3]))
    paths = sorted(here.glob("*.gz"))
    assert {p.name for p in paths} == {
        f"{x}{x}{z}{t}-1010Y-ESS.gz" for x in (3, 5) for z in (0, 1, 3, 5) for t in "DT"
    }
    for path in paths:
        probe(path, False)
    later = sorted((here / "G270").glob("*.gz"))
    assert {p.name for p in later} == {
        p.name for p in paths if p.stem[:4] not in ("330D", "550D")
    }
    for path in later:
        probe(path, True)
    print("PASS")


def probe(path, restricted):
    target, key, flags = path.stem.split("-")
    cert = json.load(gzip.open(path))
    jobs = {}
    for k, v in cert:
        if k[0] != "p":
            continue
        req, flag = core.request(target, k, key)
        if restricted:
            kernel = price if target[2] == "0" else corrected
            costs = kernel(req, flag, "G270", k[1:4])
        else:
            costs = core.compute_price((req, flag))
        if (req, flag) in jobs:
            assert jobs[req, flag] == costs
        jobs[req, flag] = costs
    weight = sum(v for k, v in cert if k[0] == "p")
    try:
        core.check(
            target,
            key,
            cert,
            jobs,
            verifier.B,
            keep70=True,
            boost=True,
            parity112="E",
            parity352="S",
            parity448="S",
        )
    except AssertionError as error:
        ((label, gap),) = error.args
        assert label == key and gap < 0 and weight > 0
        print(
            "G270" if restricted else "ordinary",
            path.stem,
            "tests",
            sum(k[0] == "p" for k, v in cert),
            "normalized margin",
            gap * 10**15 // weight,
        )
    else:
        raise RuntimeError("Recheck this candidate")


if __name__ == "__main__":
    run()
