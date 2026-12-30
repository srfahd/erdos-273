"""Reprice the same support comparison for several forbidden positions."""
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from right600V import check as trial
from right600V.check import core,base,install,cut,request,cell,prev,position

labels=(112,280,420,396,462)
domains=tuple(f"{a}-{r}" for a in ("012","013") for r in range(4) if (a,r)!=("012",2))
tags=tuple(f"{t}-6089{m}" for t in domains for m in labels)


def code_for(tag):
    return trial.code_for(tag)


def allowed(tag,m,r,code,u,c):
    goal=int(tag.split("-")[2][4:])
    if m==goal:
        if m in (112,280):return r%4==2
        if m==420:return r%12==6
        if m in (396,462):return r%6!=4
        raise ValueError(goal)
    if goal in (396,462):
        if m in (112,280):return r%4==0
        if m==420:return r%12 in (0,4,10)
    if m in (112,280):return r%2==0
    if m==600:return r%6 in (0,4)
    if m==198:return r%6==4
    return trial.allowed(tag,m,r,code,u,c)


def certificates():
    weights=base.certificates(here,[d+"-"+stage for d in domains for stage in "67"])
    return {t:weights[t[:5]+("-7" if t.endswith(("396","462")) else "-6")] for t in tags}


if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    install()
    bounds=core.revised(note,update)
    cert=certificates()
    print("case tests grouped base credit margin")
    for tag in tags:
        row=trial.run(tag,cert[tag],bounds,allowed)
        print(*row,flush=True)
        assert row[-1]>0
