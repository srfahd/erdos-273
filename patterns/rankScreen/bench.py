"""Exact first-hit screening. Batch all domains of each table into one call."""
import ctypes as ct
from argparse import ArgumentParser
import json
from pathlib import Path
import sys
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")
root = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
from batch111 import screen

tables = ("batch111", "batchSmallDV", "batch420DV", "blendDV", "gridDV", "batchDKX", "batch101W")


def partial(axes, dtype):
    values = np.zeros(1, dtype=dtype)
    for axis in axes:
        values = (np.array(axis, dtype=dtype)[:,None] + values).ravel()
    return values


def encode(rows, split):
    """Integer ranks with duplicates. The first coordinate varies fastest."""
    for threshold, axes in rows:
        largest = max(threshold, sum(max(a) for a in axes))
        dtype = np.int64 if largest < 2**63 else object
        needed = threshold - partial(axes[:split], dtype)
        right = partial(axes[split:], dtype)
        order = np.argsort(needed)
        left = np.empty(len(order), dtype=np.uint16)
        left[order] = np.arange(len(order), dtype=np.uint16)
        yield left
        yield np.searchsorted(needed[order], right, side="right").astype(np.uint16)


def layout(domains):
    parts, meta = [], []
    start = offset = 0
    assert 0 < len(domains) <= 65535
    for rows in domains:
        mid, width, n = screen.split(rows)
        assert 0 < width <= 65535 and 0 < len(rows) <= 255
        meta.append((width, n//width, len(rows), start, offset))
        start += n
        offset += len(rows) * (width + n//width)
        assert max(start,offset) <= screen.LIMIT
        parts.extend(encode(rows,mid))
    ranks = np.concatenate(parts)
    assert ranks.size == offset and ranks.dtype == np.uint16
    return np.array(meta,dtype=np.uint32), ranks, np.empty(start,dtype=np.uint8)


def evaluator(path):
    lib = ct.CDLL(str(path.resolve()))
    run = lib.rankscreen
    run.argtypes = [ct.c_uint32]*3 + [ct.c_void_p]*3
    run.restype = ct.c_int
    def once(domains):
        panels, ranks, out = layout(domains)
        status = run(len(panels),out.size,ranks.size,panels.ctypes.data,ranks.ctypes.data,out.ctypes.data)
        if status:
            raise RuntimeError(f"rankscreen status {status}")
        return out
    return once


def test(once):
    # Every integer interval, tie, large negative deficit and non-hit is
    # checked by original Python sums, independently of the bitset algorithm.
    from itertools import product
    from random import Random
    rng = Random(273)
    big = 2**126
    sample = [[(big,[(0,1,1,big),(0,big-1,big,big+1)]),
               (1,[(0,0,1,1),(0,0,1,1)])],
              [(1,[(0,),(0,)])]*254 + [(0,[(0,),(0,)])],
              [(65535,[tuple(range(65535)),(0,65535)])]]
    # Exercise the maximum allowed left width without making its square.
    # The reference split minimizes the sum of widths and uses both nonempty halves.
    for scale in (1,2**32-1,2**63-1,2**63,10**40):
        for size in (1,2,7,17,257):
            sample.append([(rng.randrange(4)*scale, [
                tuple(rng.randrange(3)*scale for i in range(size)),
                tuple(rng.randrange(3)*scale for i in range(3))]) for _ in range(7)])
    expected = []
    for rows in sample:
        choices = [range(len(a)) for a in reversed(rows[0][1])]
        for indices in product(*choices):
            expected.append(next((k for k,(t,axes) in enumerate(rows,1)
                              if sum(a[i] for a,i in zip(axes,reversed(indices))) >= t),0))
    assert np.array_equal(once(sample),expected)
    print("synthetic",len(expected),"PASS")


def benchmark(name, once, repeats, source=None, save=None):
    if source is None:
        directory = root/name
        source = directory/"cuts.json"
        lines = (directory/("check.txt" if name=="batch111" else "screen.txt")).read_text().splitlines()
    else:
        lines = None
    data = json.loads(source.read_text())
    domains = [screen.matrix(cuts) for cuts in data.values()]
    def bitsets():
        return [list(screen.bitsets(rows)) for rows in domains]
    once(domains)
    bitsets()
    masks, cpu = screen.timed(bitsets,repeats)
    actual, device = screen.timed(lambda:once(domains),repeats)
    start = left = 0
    if lines is not None:
        assert len(lines)==len(domains)+3 and lines[-1]=="PASS"
    for j,(tag,rows,expected) in enumerate(zip(data,domains,masks)):
        _,width,n = screen.split(rows)
        screen.validate(actual[start:start+n],expected,width)
        counts = [sum(map(int.bit_count,group)) for group in expected]
        assert sum(counts)==n
        if lines is not None:
            assert lines[j+1].split()[:-1]==[tag,str(n),*map(str,counts)]
        left += counts[-1]
        start += n
    assert start==actual.size
    if save is not None:
        # All decisions, ordered as in the input. Avoid clobbering an older run.
        with save.open("xb") as file:
            file.write(memoryview(actual))
    print(name,len(domains),start,left,round(cpu*1000,3),round(device*1000,3),flush=True)
    return start,left,cpu,device


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("library",type=Path)
    parser.add_argument("--repeat",type=int,default=3)
    choice = parser.add_mutually_exclusive_group()
    choice.add_argument("--table",choices=tables,action="append")
    choice.add_argument("--input",type=Path,help="A new integer table in cuts.json format")
    parser.add_argument("--save",type=Path,help="New file for verified one-byte row numbers with --input")
    args = parser.parse_args()
    assert args.repeat > 0
    if args.save and not args.input:
        parser.error("--save needs --input")
    once = evaluator(args.library)
    test(once)
    print("table domains decisions residual cpu-ms rank-ms")
    if args.input:
        stats = [benchmark(args.input.name,once,args.repeat,args.input,args.save)]
    else:
        stats = [benchmark(name,once,args.repeat) for name in (args.table or tables)]
    n,left,cpu,device = map(sum,zip(*stats))
    print("sum",n,left,round(cpu*1000,3),round(device*1000,3))
    print("PASS")


if __name__=="__main__":
    main()
