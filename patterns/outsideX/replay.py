"""Reproduce the ten blocks after the fourteen-label support theorem."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor, as_completed
from itertools import product
from pathlib import Path
import sys
if not __debug__:raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
from common111V.replay import verify

blocks={
    "loc198X":(9,1012),"nextX":(42,4248),"pair3X":(18,2823),
    "quarterX":(18,3870),"fiveX":(30,4290),"doubleX":(14,2588),
    "ninthX":(19,2866),"half336X":(18,2622),"outsideX":(39,6051),
    "outsideX/rows":(39,6051)
}


def read(block,mode):
    name,_,script=block.partition("/")
    file=(script+"-" if script else "")+mode+".txt"
    rows=(root/name/file).read_text().splitlines()
    head=rows[0].split()
    assert head[:2]==["case","tests"] and head[-1]=="margin"
    data={}
    for line in rows[1:]:
        key,*values=line.split()
        record=dict(zip(head[1:],map(int,values),strict=True))
        n,v=record["tests"],record["margin"]
        if "base" in record:
            assert v==record["base"]+record["intersection"]
            assert record["intersection"]>=0
        assert n>=record.get("combined",0)>=record.get("double",0)>=0
        assert n>0 and v>0 and key not in data
        data[key]=(n,v)
    assert blocks[block]==(len(data),sum(n for n,v in data.values()))
    return data


def cover(tables):
    q3=("0XL0","0XL2","3XL0")
    allq=(*q3,"1XL0")
    thirds="012"
    def names(name):return set(tables[name])
    def tags(*axes):return {"".join(x) for x in product(*axes)}
    assert names("loc198X")=={k+"99" for k in allq if k!="0XL2"}|tags(("0XL2",),("98","09","92","20","24","26"))
    assert names("nextX")==tags(allq,"DEF",thirds)|tags(("1XL0",),"AC",thirds)
    assert names("pair3X")==tags(q3,"OH",thirds)
    assert names("quarterX")==tags(("1XL0",),"01",thirds,thirds)
    five=tags(q3,"01")-{"3XL01"}
    diff={y+w for y,w in product(thirds,repeat=2) if y!=w}
    assert names("fiveX")==tags(five,diff)
    assert names("doubleX")=={"3XL01"+a+d for a in diff for d in ("XHO" if "0" not in a else "XN")}
    matched=tags(q3,"01",{y+y for y in thirds})
    assert names("ninthX")=={a+d for a in matched for d in ("HO" if a=="3XL0122" else "N")}
    assert names("half336X")==matched
    cases=tags(five,"OH","x",thirds)|tags(("3XL01",),("NX","OI","HI"),thirds)
    assert names("outsideX")==names("outsideX/rows")==cases
    assert {k:n for k,(n,_) in tables["outsideX"].items()}=={
        k:n for k,(n,_) in tables["outsideX/rows"].items()}


def table():
    print("block comparisons tests minimum-fast minimum-signed")
    tables={}
    for name,(c,n) in blocks.items():
        a,b=[read(name,m) for m in ("fast","signed")]
        assert {k:w for k,(w,v) in a.items()}=={k:w for k,(w,v) in b.items()}
        tables[name]=a
        print(name,c,n,*(min(v for w,v in t.values()) for t in (a,b)))
    cover(tables)
    print("total",sum(c for c,n in blocks.values()),sum(n for c,n in blocks.values()))
    print("PASS")


def jobs(paths,prices):
    for block in blocks:
        name,_,script=block.partition("/")
        for mode in ("fast","signed"):
            yield name,script or "check",(script+"-" if script else "")+mode,(*paths,"--"+mode)
        if script:
            yield name,"rowdirect","rowdirect",()
            if prices:yield name,"rowaudit","rowaudit",(paths[0],"--signed")
            continue
        yield name,"audit","audit",()
        if prices:yield name,"review","review",(*paths,"--signed")
    yield "loc198X","transport","transport",()
    yield "nextX","direct","direct",()


if __name__=="__main__":
    p=ArgumentParser(description=__doc__)
    p.add_argument("--full",nargs=2,type=Path,metavar=("NOTE25","UPDATE"))
    p.add_argument("--parallel",type=int,default=2)
    p.add_argument("--skip-prices",action="store_true",help="omit additional integrations")
    args=p.parse_args()
    table()
    if args.full:
        paths=tuple(x.resolve(strict=True) for x in args.full)
        # Reconstruct the supporting table before reading it as input.
        print("MATCH",verify(("supportX60V","check","signed",(*paths,"--signed"))),flush=True)
        tasks=list(jobs(paths,not args.skip_prices))
        tasks.sort(key=lambda t:(t[1]!="review",t[0]!="ninthX"))
        with ThreadPoolExecutor(max_workers=args.parallel) as pool:
            pending=[pool.submit(verify,t) for t in tasks]
            for f in as_completed(pending):print("MATCH",f.result(),flush=True)
        print("PASS",len(tasks)+1,"transcripts")
