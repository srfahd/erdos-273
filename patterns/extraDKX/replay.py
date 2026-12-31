"""Verify the final fourteen blocks excluding even 270 under the stated frame."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor, as_completed
from itertools import product
from pathlib import Path
from tempfile import TemporaryDirectory
import gzip
import json
import subprocess
import sys
if not __debug__:raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
from common111V.replay import verify

blocks={
    "supportDKX":(7,1165),"private1008X":(7,965),"outer810X":(17,2625),
    "meet336X":(14,1659),"half540X":(45,6674),"half540X/lift":(7,1165),
    "right540X":(42,5142),"pair810X":(13,1945),"batchDKX":(62,9653),
    "mark400DKX":(64,9296),"single810X/private":(7,1165),"single810X":(26,4031),
    "jointDKX":(14,1998),"end0DKX":(39,4968),"quarter400X":(18,2817),"extraDKX":(6,1042)
}
modes=("fast","signed")


def read(block,mode):
    name,_,stage=block.partition("/")
    file=root/name/((stage+"-" if stage else "")+mode+".txt")
    lines=file.read_text().splitlines()
    data={}
    for line in lines[1:]:
        key,*nums=line.split()
        if "XL" not in key:break
        if stage=="private":
            m,n,u,v=map(int,nums)
            assert m in (280,400,490,640,700,880) and v>0 and (m==880 or u>0)
            assert data.setdefault(key,n)==n
            continue
        n,*values=map(int,nums)
        assert n>0 and key not in data
        data[key]=n
        if name=="supportDKX":assert values[-1]>0
        elif name=="private1008X":assert min(values[:2])>=326 and values[2]>0
        elif name=="jointDKX":assert values[-1]>=1037
        elif name in ("outer810X","single810X"):
            a,b,c=values
            assert a-b==c>0
        elif stage=="lift" or name=="pair810X":assert min(values)>0
        else:assert sum(values[:-1])==values[-1]>0
    assert (len(data),sum(data.values()))==blocks[block],block
    return data


def placements(first):
    path=root/"batchDKX"
    rows=json.loads((path/"cuts.json").read_text())
    with gzip.open(path/"weights.gz") as stream:weights=json.load(stream)
    assert set(rows)=={q+"XL"+i+h+s+r for q,i in ("00","02","30")
                       for h,s,r in product("01","04" if q=="0" else "37","0246") if i!=r}
    assert set(weights)=={k for k in rows if len(rows[k])==2}
    count=sum(first[k[:5]+(k[5] if k[:5]=="3XL01" else "9")] for k in rows)
    count+=sum(key[0]=="p" for cert in weights.values() for key,w in cert)
    assert (sum(map(len,rows.values())),count)==blocks["batchDKX"]
    live={k for k,lists in rows.items() if max(row["base"] for row in lists)<=0}
    assert live==set((path/"support.txt").read_text().splitlines()[1].split()[1:])
    assert len(live)==14
    return live


def table():
    print("block comparisons tests")
    tags={}
    for block,(n,count) in blocks.items():
        if block!="batchDKX":
            first=read(block,"fast")
            assert first==read(block,"signed")
            tags[block]=first
        print(block,n,count)
    live=placements(tags["supportDKX"])
    assert live==set(tags["jointDKX"])
    all8={k+e for k,e in product(live,"01234567")}
    left={k+e for k,e in product(("3XL0172","3XL0174","3XL0176"),"01234567")}
    zero={k+e for k in live if k.startswith("0") and k not in ("0XL2004","0XL2040")
          for e in "1357"}
    assert len(zero)==len(left)==24 and all8-set(tags["mark400DKX"])==left|zero
    reps=set()
    for k in zero:
        i,h,s,r,e=map(int,k[3:])
        if not i and r==6:r=2
        if i==2 and s==4:s=0
        if e==5:e=1
        head=f"0XL{i}{h}{s}{r}{e}"
        reps.update(head+f"{j:02d}" for j in (range(16) if i==2 and e==1 else (99,)))
    assert reps==set(tags["end0DKX"])
    assert set(tags["quarter400X"])=={k for k in left if k[-1] not in "15"}
    assert left-set(tags["quarter400X"])==set(tags["extraDKX"])
    print("total",sum(n for n,v in blocks.values()),sum(v for n,v in blocks.values()))
    print("placements",36,len(live),len(all8),len(left|zero),len(left),len(tags["extraDKX"]),0)
    print("PASS")


def jobs(paths):
    signed=(*paths,"--signed")
    yield "half540X","split","split",signed
    yield "outer810X","private","private",()
    yield "single810X","regional","regional",signed
    yield "extraDKX","direct","direct",signed
    yield "batchDKX","positions","positions",()
    yield "batchDKX","audit","audit",signed
    for mode in modes:
        yield "batchDKX","support","support",(*paths,"--"+mode)
    for block in blocks:
        if block=="batchDKX":continue
        name,_,stage=block.partition("/")
        for mode in modes:
            yield name,stage or "check",(stage+"-" if stage else "")+mode,(*paths,"--"+mode)
        if stage:continue
        use=name in ("private1008X","outer810X","pair810X","single810X","jointDKX")
        yield name,"audit","audit",signed if use else ()
        if name!="jointDKX":yield name,"review","review",signed


def exports(paths):
    cwd=root/"batchDKX"
    def compute(mode):
        return subprocess.check_output([sys.executable,"-B","export.py",*paths,"--"+mode],cwd=cwd)
    assert compute("fast")==(cwd/"cuts.json").read_bytes()
    with TemporaryDirectory() as folder:
        signed=Path(folder)/"signed.json"
        signed.write_bytes(compute("signed"))
        print("MATCH",verify(("batchDKX","masks","masks",(signed,))),flush=True)
    return "batchDKX/cuts.json"


if __name__=="__main__":
    p=ArgumentParser(description=__doc__)
    p.add_argument("--full",nargs=2,type=Path,metavar=("NOTE25","UPDATE"))
    p.add_argument("--parallel",type=int,default=2)
    args=p.parse_args()
    table()
    if args.full:
        paths=tuple(x.resolve(strict=True) for x in args.full)
        tasks=list(jobs(paths))
        tasks.sort(key=lambda t:(t[1]!="split",t[0]!="batchDKX",t[1]!="review"))
        with ThreadPoolExecutor(max_workers=args.parallel) as pool:
            pending=[pool.submit(exports,paths)]+[pool.submit(verify,t) for t in tasks]
            for f in as_completed(pending):print("MATCH",f.result(),flush=True)
        print("PASS",len(tasks)+2,"transcripts")
