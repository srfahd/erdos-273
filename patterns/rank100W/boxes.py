"""Express the undecided set as disjoint Cartesian products of original addresses."""
from argparse import ArgumentParser
from functools import lru_cache
import json
from math import prod
from pathlib import Path
import numpy as np
if __package__:
    from .verify import matches
else:
    from verify import matches

if not __debug__:
    raise RuntimeError("Enable assertions")


def partition(live, groups):
    """First coalesce identical slices on each axis, then split adaptively."""
    names = list(groups)
    choices = []
    for axis, name in enumerate(names):
        rows = np.moveaxis(live, axis, 0)
        assert len(rows) == len(groups[name])
        first, sets = {}, {}
        for j, (row, group) in enumerate(zip(rows, groups[name].values())):
            key = row.tobytes()
            first.setdefault(key, j)
            sets.setdefault(key, []).extend(group)
        choices.append(list(sets.values()))
        live = np.take(live, list(first.values()), axis=axis)

    @lru_cache(None)
    def split(axes, raw):
        if not any(raw):
            return 0, None
        if all(raw):
            return 1, None
        shape = tuple(live.shape[i] for i in axes)
        table = np.frombuffer(raw, dtype=np.bool_).reshape(shape)
        best = len(raw)
        decision = None
        for offset, axis in enumerate(axes):
            rest = axes[:offset] + axes[offset+1:]
            children = {}
            for j, row in enumerate(np.moveaxis(table, offset, 0)):
                children.setdefault(row.tobytes(), []).append(j)
            step = axis, rest, children
            if len(children) == 1:
                return split(rest, next(iter(children)))[0], step
            count = 0
            for key in children:
                count += split(rest, key)[0]
                if count >= best:
                    break
            if count < best:
                best, decision = count, step
        assert decision is not None
        return best, decision

    def emit(axes, raw, selected):
        count, decision = split(axes, raw)
        if count == 0:
            return
        if decision is None:
            yield {name: sorted((v for j in selected.get(i, range(len(choices[i])))
                                 for v in choices[i][j]), key=int)
                   for i, name in enumerate(names)}
        else:
            axis, rest, children = decision
            for key, indices in children.items():
                yield from emit(rest, key, {**selected, axis: indices})

    start = tuple(range(live.ndim)), live.tobytes()
    boxes = list(emit(*start, {}))
    assert len(boxes) == split(*start)[0]
    split.cache_clear()
    return boxes


def verify(rows, boxes):
    """Check all six maxima separately and check the union on every original tuple."""
    axes = rows[0]["gain"]
    indices = {k: {v:j for j,v in enumerate(opts)} for k,opts in axes.items()}
    mark = np.zeros(tuple(len(opts) for opts in axes.values()), dtype=np.bool_)
    total = 0
    for box in boxes:
        assert list(box) == list(axes)
        assert all(v and len(v) == len(set(v)) for v in box.values())
        for row in rows:
            assert row["base"] + sum(max(row["gain"][k][u] for u in us)
                                     for k,us in box.items()) <= 0
        ix = np.ix_(*[[indices[k][u] for u in us] for k,us in box.items()])
        assert not mark[ix].any()
        mark[ix] = True
        total += prod(len(us) for us in box.values())
    assert total == mark.sum()
    assert np.array_equal(mark, matches(rows).T == 0)
    return total


if __name__ == "__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("--save",type=Path)
    p.add_argument("--compact",type=Path,help="Use a binary rank screen of compact.json")
    args = p.parse_args()
    here = Path(__file__).resolve().parent
    data, reduced, groups = [json.loads((here / (name+".json")).read_text())
                             for name in ("cuts","compact","groups")]
    assert list(data) == list(groups) == list(reduced)
    buf = None if args.compact is None else args.compact.read_bytes()
    start = 0
    out = {}
    for tag, rows in reduced.items():
        small = matches(rows)
        end = start + small.size
        if buf is not None:
            assert small.tobytes() == buf[start:end]
        start = end
        boxes = partition(small.T == 0, groups[tag])
        total = verify(data[tag], boxes)
        out[tag] = boxes
        print(tag, "boxes", len(boxes), "undecided", total)
    assert buf is None or start == len(buf)
    if args.save:
        with args.save.open("x") as f:
            json.dump(out, f, separators=(",",":"))
            f.write("\n")
    print("PASS")
