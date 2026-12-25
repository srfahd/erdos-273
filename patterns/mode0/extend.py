"""Replay the remaining eighty shapes, allowing arbitrary classes at 256 and 486."""

import check as w

near = (25, 29, 37, 41, 45, 61)
base = w.json.load(w.gzip.open(w.here / "cert.json.gz"))
extra = w.json.load(w.gzip.open(w.here / "extra.json.gz"))
assert len(base) == 16 and len(extra) == len(near)


def certificate(mask):
    if mask in near:
        return extra[near.index(mask)]
    return base[mask % 16 + (8 if mask >= 64 else 0)]


masks = [m for m in range(16, 128) if m < 64 or m % 16 < 8]
assert len(masks) == 80
if __name__ == "__main__":
    for mask in masks:
        w.setup(mask)
        cert = certificate(mask)
        v = w.verify(cert)
        print(
            "mask",
            mask,
            "records",
            len(cert),
            "region tests",
            sum(a[0] == "p" for a, b in cert),
            "margin floor at 10^15",
            v * 10**15 // 1,
            flush=True,
        )
        assert v > 0
    print("PASS")
