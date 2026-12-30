"""Project the undecided tuples onto failures and the seven domains."""
from collections import Counter
from itertools import product
from pathlib import Path
import json

from eight import fail, compact
from screen import bitsets, matrix, split

if not __debug__:
    raise RuntimeError("Enable assertions")


def signatures(columns):
    for vals in product(*reversed(list(columns.values()))):
        yield tuple(int(m) for m,v in zip(columns,reversed(vals))
                    if int(m) in fail and v in fail[int(m)])


def count(cuts):
    rows = matrix(cuts)
    i,width,n = split(rows)
    columns = cuts[0]["gain"]
    keys = list(columns)
    left = Counter()
    for k,sig in enumerate(signatures({m:columns[m] for m in keys[:i]})):
        left[sig] |= 1 << k
    assert sum(left.values()) == (1 << width)-1
    free = list(bitsets(rows))[-1]
    result = Counter()
    right = signatures({m:columns[m] for m in keys[i:]})
    for sig,bits in zip(right,free,strict=True):
        if not bits:
            continue
        for other,mask in left.items():
            value = (bits & mask).bit_count()
            if value:
                result[other+sig] += value
    assert sum(result.values()) == sum(v.bit_count() for v in free)
    return result


def main():
    data = json.loads(Path(__file__).with_name("cuts.json").read_text())
    counts = [count(c) for c in data.values()]
    total = sum(counts,Counter())
    expected = {tuple(m for m,v in zip(compact,bits) if v)
                for bits in product(range(2),repeat=len(compact))
                if sum(t*v for t,v in zip(compact.values(),bits))<13}
    assert set(total) == expected
    print("failed labels | total |", *data)
    for sig,n in sorted(total.items(),key=lambda item:(item[1],item[0])):
        print(",".join(map(str,sig)) or "-", "|", n, "|", *(c[sig] for c in counts))
    print("patterns",len(total),"tuples",sum(total.values()))
    print("PASS")


if __name__ == "__main__":
    main()
