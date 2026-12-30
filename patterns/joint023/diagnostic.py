"""Recompute inconclusive comparisons separately from the positive tables."""
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from left198T import check as left
from same100T import check as right
base=left.base
left_tags=tuple(f"3-{v}-h" for v in ("00","10","11"))
right_tags=("0","3")


def rule_left(tag,m,r,code,u,c):
    if m==198:return r%6==4
    return left.allowed(tag,m,r,code,u,c)


def main():
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    base.core.tables(note)
    left.install()
    bounds=base.core.revised(note,update)
    certs=base.certificates(here,left_tags+right_tags)
    print("region case tests grouped base credit margin")
    for zone,model,tags,rule in ((0,left,left_tags,rule_left),
                                 (1,right,right_tags,right.allowed)):
        model.install()
        for tag in tags:
            row=base.run(tag,certs[tag],bounds,model.code_for(tag),rule)
            print(zone,*row,flush=True)
            assert row[-1]<0


if __name__=="__main__":
    main()
