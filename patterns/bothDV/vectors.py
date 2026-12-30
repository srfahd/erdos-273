"""Which new necessary condition excludes each earlier price vector?"""
from pathlib import Path
import json
if not __debug__:raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parents[1]
for folder in ("batch420DV","gridDV"):
    data=json.loads((root/folder/"vectors.json").read_text())
    assert len(set(data["labels"]))==len(data["labels"])==544
    assert len(data["vectors"])==12
    first,second=[],[]
    for tag,v in sorted(data["vectors"].items()):
        assert len(v)==544
        r=dict(zip(data["labels"],v))
        if r[198]%6!=4:first.append(tag)
        else:
            assert r[462]%6!=4
            second.append(tag)
    print(folder,"A",*first,"B",*second)
    assert len(first)==9 and second==["0DS0","0DS2","0FS2"]
print("PASS")
