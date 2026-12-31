"""Reduce each axis for the joint undecided set. Preserve every original address."""
from pathlib import Path
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")


def reduce_domain(rows):
    assert rows and all(type(r["base"]) is int for r in rows)
    axes=list(rows[0]["gain"])
    assert len(axes)>1 and all(set(r["gain"])==set(axes) for r in rows)
    groups={}
    for m in axes:
        values=rows[0]["gain"][m]
        assert values and all(set(r["gain"][m])==set(values) for r in rows)
        by_gain={}
        for u in values:
            key=tuple(r["gain"][m][u] for r in rows)
            assert all(type(g) is int and g>=0 for g in key)
            if all(g+r["base"]<=0 for r,g in zip(rows,key)):
                by_gain.setdefault(key,[]).append(u)
        if not by_gain:
            return [],{}
        groups[m]={v[0]:v for v in by_gain.values()}
    cuts=[dict(r,gain={m:{v:r["gain"][m][v] for v in groups[m]} for m in axes})
          for r in rows]
    return cuts,groups


def reduce_all(data):
    cuts,expansion={},{}
    for tag,rows in data.items():
        small,groups=reduce_domain(rows)
        if small:
            cuts[tag]=small
        expansion[tag]=groups
    return cuts,expansion


if __name__=="__main__":
    if len(sys.argv)!=3:
        raise SystemExit("usage: compact.py cuts.json new_directory")
    source,out=map(Path,sys.argv[1:])
    cuts,groups=reduce_all(json.loads(source.read_text()))
    out.mkdir()
    (out/"compact.json").write_text(json.dumps(cuts,indent=1)+"\n")
    (out/"groups.json").write_text(json.dumps(groups,indent=1)+"\n")
