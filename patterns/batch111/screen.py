"""Exact integer screening with a bitset reference and optional GPU cross-check."""
from argparse import ArgumentParser
from bisect import bisect_left
from ctypes import CDLL, POINTER, c_uint32, c_int
from itertools import product
from math import prod
from pathlib import Path
from statistics import median
from time import perf_counter
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
LIMIT = 2**32-1


def matrix(cuts):
    axes = list(cuts[0]["gain"])
    choices = [tuple(cuts[0]["gain"][m]) for m in axes]
    assert len(axes) > 1 and all(choices)
    rows = []
    for c in cuts:
        assert set(c["gain"]) == set(axes) and type(c["base"]) is int
        need = max(0, 1-c["base"])
        values = []
        for m, labels in zip(axes,choices):
            g = c["gain"][m]
            assert set(g) == set(labels)
            assert all(type(u) is int and u>=0 for u in g.values())
            values.append(tuple(g[k] for k in labels))
        rows.append((need,values))
    return rows


def narrow(rows):
    # Round contributions down, thresholds up. No device may claim a false hit.
    for need,values in rows:
        unit = max(1, (need+LIMIT-1)//LIMIT)
        target = (need+unit-1)//unit
        assert target <= LIMIT
        yield target, [tuple(min(target,v//unit) for v in column) for column in values]


def split(rows):
    shape = [len(c) for c in rows[0][1]]
    size = prod(shape)
    i = min(range(1,len(shape)),key=lambda i:prod(shape[:i])+prod(shape[i:]))
    return i, prod(shape[:i]), size


def bitsets(rows):
    """First matching row for every scenario, without visiting each scenario."""
    split_at, width, n = split(rows)
    full = (1 << width)-1
    free = [full]*(n//width)
    for need, values in rows:
        # Bit k represents assignment k of the first coordinates, axis 0 fastest.
        left = [sum(v) for v in product(*reversed(values[:split_at]))]
        order = sorted(range(width),key=left.__getitem__,reverse=True)
        keys, prefixes = [], [0]
        for k in order:
            keys.append(-left[k])
            prefixes.append(prefixes[-1] | (1 << k))
        right = product(*reversed(values[split_at:]))
        hits = []
        for j, t in enumerate(right):
            # -left <= right - need, including ties.
            end = bisect_left(keys, sum(t)-need+1)
            mask = prefixes[end] & free[j]
            free[j] ^= mask
            hits.append(mask)
        yield hits
    yield free


def validate(actual, packed, width):
    """Independent, exhaustive comparison even when the residual is nonempty."""
    import numpy as np
    def as_bits(x):
        data = np.packbits(x.reshape(-1,width),axis=1,bitorder="little")
        return [int.from_bytes(b,"little") for b in data]
    assert actual.max() < len(packed)
    for i,expected in enumerate(packed):
        assert as_bits(actual==((i+1)%len(packed))) == expected


def device(path, rows):
    import numpy as np
    dll = CDLL(str(path.resolve()))
    run = dll.evaluate
    ptr = POINTER(c_uint32)
    run.argtypes = [c_uint32]*4+[ptr]*4
    run.restype = c_int
    n, stride = 1, 0
    dims = []
    for axis in rows[0][1]:
        dims.append([n,len(axis),stride])
        n *= len(axis)
        stride += len(axis)
    assert 0 < n <= LIMIT and 0 < len(rows)*stride <= LIMIT and len(dims)*3 <= LIMIT
    axes = np.array(dims,dtype=np.uint32)
    req = np.array([t for t,_ in rows],dtype=np.uint32)
    gain = np.array([[x for a in v for x in a] for _,v in rows],dtype=np.uint32)
    out = np.empty(n,dtype=np.uint32)
    args = (n,len(rows),len(dims),stride,*(a.ctypes.data_as(ptr) for a in (axes,req,gain,out)))
    def once():
        # Keep buffers and library alive for the lifetime of the closure.
        assert axes.size and req.size and gain.size and dll
        status = run(*args)
        if status:
            raise RuntimeError(f"evaluate failed with status {status} in {path}")
        return out
    return once


def timed(fn, repeats):
    times = []
    for _ in range(repeats):
        start = perf_counter()
        answer = fn()
        times.append(perf_counter()-start)
    return answer, median(times)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=here/"cuts.json")
    parser.add_argument("--library", type=Path, action="append", default=[])
    parser.add_argument("--repeat", type=int, default=1)
    parser.add_argument("--save-residual", type=Path,
                        help="Directory for exact residual bitmaps and coordinates")
    args = parser.parse_args()
    assert args.repeat > 0
    cases = json.loads(args.input.read_text())
    total, remaining, missed = 0, 0, 0
    timings = [0.0]*(len(args.library)+1)
    print("domain tuples first-matches-by-row residual missed-by-32bit")
    for tag,cuts in cases.items():
        rows = matrix(cuts)
        packed = list(narrow(rows))
        _,width,n = split(rows)
        exact,dt = timed(lambda:list(bitsets(rows)),args.repeat)
        timings[0] += dt
        small = list(bitsets(packed))
        for index,path in enumerate(args.library,1):
            once = device(path,packed)
            once()  # warm up pipeline, runtime and memory before timing
            actual,dt = timed(once,args.repeat)
            timings[index] += dt
            validate(actual,small,width)
        assert all(q & ~r == 0 for q,r in zip(exact[-1],small[-1]))
        if args.input == here/"cuts.json":
            assert exact == small, "The reference cuts should preserve even the first hit"
        if args.save_residual:
            args.save_residual.mkdir(parents=True,exist_ok=True)
            index = list(cases).index(tag)
            spec = {"domain":tag, "axes":[[key,list(v)] for key,v in cuts[0]["gain"].items()],
                    "width":width, "tuples":n}
            root = args.save_residual / f"residual-{index}"
            root.with_suffix(".json").write_text(json.dumps(spec,indent=2)+"\n")
            with root.with_suffix(".bin").open("wb") as target:
                for bits in exact[-1]:
                    target.write(bits.to_bytes((width+7)//8,"little"))
        counts = [sum(map(int.bit_count,mask)) for mask in exact]
        assert sum(counts) == n
        lost = sum(map(int.bit_count,small[-1]))-counts[-1]
        print(tag,n,*counts,lost,flush=True)
        total += n
        remaining += counts[-1]
        missed += lost
    print("total",total,"positive",total-remaining,"residual",remaining,"missed",missed)
    print("PASS")
    for name,duration in zip(["bitsets",*args.library],timings):
        print(name, "sum of medians (s)", round(duration,6), file=sys.stderr)


if __name__ == "__main__":
    main()
