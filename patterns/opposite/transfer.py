"""Measure the signed gap of three archived weight vectors on 355T."""

from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / "by112"))
import check as verifier

core = verifier.core


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired"}
    verifier.start(*map(Path, sys.argv[1:3]))
    target = "355T"
    key = "1110Y"
    print("source target tests original transferred")
    for source in ("351T", "353D", "533T"):
        path = root / "by112" / source / f"{source}-{key}-LS.gz"
        n, original = verifier.test(path)
        cert = json.load(gzip.open(path))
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
            )
        except AssertionError as error:
            ((label, gap),) = error.args
            assert label == key and gap < 0 and weight > 0
            print(path.stem, target, n, original, gap * 10**15 // weight)
        else:
            raise RuntimeError("Check the successful transfer")
    print("PASS")


if __name__ == "__main__":
    run()
