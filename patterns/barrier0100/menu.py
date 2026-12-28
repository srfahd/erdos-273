"""Candidate words and finite menu for the 555T relaxation."""

from itertools import product
from pathlib import Path
import gzip, json

here = Path(__file__).resolve().parent
words = tuple(
    sorted(
        ["0000100", "0001100"]
        + [
            "010" + h + a + "0" + b
            for h, a, b in product("01", "0135", "03")
            if b == "0" or a == "1" or (a == "0" and h == "0")
        ]
    )
)
assert len(set(words)) == 13


def caps():
    menu = set(
        product(
            (0, 200, 248, 400, 449, 600),
            (0, 143, 163, 286, 306),
            (0, 91, 99, 182, 196, 273, 286),
        )
    )
    bank = {z: set(menu) for z in (0, 1, 3, 5)}
    for dest in ("even66", "even66b"):
        for path in sorted((here.parent / dest).glob("*-555T.gz")):
            for k, v in json.load(gzip.open(path)):
                if k[0] == "p":
                    assert k[2] == 2 and k[6:8] == [5, 0]
                    bank[k[1]].add(tuple(k[3:6]))
    return {z: sorted(items) for z, items in bank.items()}


sample = (
    "0000100",
    "0001100",
    "0100000",
    "0100003",
    "0100100",
    "0100103",
    "0100300",
    "0100500",
    "0101000",
    "0101100",
    "0101103",
)
assert set(sample) <= set(words)
