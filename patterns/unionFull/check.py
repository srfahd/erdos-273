"""Different digits at 5, conditionally on no private point of 70 in R0."""

from functools import cache
from pathlib import Path
import gzip,json,sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from twoWeak import check as prev

core=prev.core
cuts="00 01 10 11 0S 1S 35X 53X 330 550 331O 333O 335O 551O 553O 555O 331D 333D 335D 551D 553D 555D 331T 551T".split()
tags=tuple(f"{n:03b}" for n in range(8))

def manifest():
    rows={}
    for cut in cuts:
        names=tags if (here/(cut+"-111.gz")).exists() else prev.tags
        for tag in names:
            rows[cut,tag]=here/(cut+"-"+tag+".gz")
    assert set(rows.values())==set(here.glob("*.gz"))
    return rows

def run():
    assert sys.argv[3] in ("--fast","--signed")
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    prev.install(True)
    print("cut case tests margin")
    for (cut,tag),path in manifest().items():
        with gzip.open(path) as stream:
            cert=json.load(stream)
        n,value=prev.verify(cut,tag,cert,bounds,True)
        print(cut,tag,n,value,flush=True)
        assert value>0
        prev.cached_union.cache_clear()

if __name__=="__main__":
    run()
