"""Replay a failed choice of weights in the single remaining 355T branch."""

from pathlib import Path
import json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "by112"))
import check as verifier

core = verifier.core


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired"}
    verifier.start(*map(Path, sys.argv[1:3]))
    target = "355T"
    key = "1110Y"
    path = here / "failed" / "355T-1110Y-LSL.json"
    cert = json.loads(path.read_text())
    reqs = {core.request(target, k, key) for k, v in cert if k[0] == "p"}
    jobs = {r: core.compute_price(r) for r in reqs}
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
            parity112="L",
            parity352="S",
            parity448="L",
        )
    except AssertionError as error:
        ((label, gap),) = error.args
        assert label == key and gap < 0 and weight > 0
        print(
            "failed weights",
            path.stem,
            "tests",
            sum(k[0] == "p" for k, v in cert),
            "normalized margin",
            gap * 10**15 // weight,
        )
    else:
        raise RuntimeError("Recheck this candidate")
    print("PASS")


if __name__ == "__main__":
    run()
