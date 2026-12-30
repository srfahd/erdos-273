"""Reproduce the twelve blocks from the common digit to the parity of 250."""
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
    "small250V":(15,1808),"markSmall60V":(16,1927),
    "same112DV":(12,1582),"same112DV/dual180":(2,312),
    "closeSameDV/pair":(1,96),"closeSameDV":(4,513),
    "bothDV":(25,2322),"end3FS0":(36,5148),
    "leftDV":(31,3778),"end0BF":(8,1078),
    "end3BC":(36,3840),"endD":(108,13900)
}
tags={q+d+"S"+i for q,d,i in product("03","BCDF","02") if q=="0" or i=="0"}


def read(block,mode):
    name,_,script=block.partition("/")
    file=(script+"-" if script else "")+mode+".txt"
    rows=(root/name/file).read_text().splitlines()
    head=rows[0].split()
    assert head[-1]=="margin"
    n=head.index("tests")
    data={}
    for line in rows[1:]:
        fields=line.split()
        key=tuple(fields[:n])
        assert key not in data
        tests,*terms,margin=map(int,fields[n:])
        if name in ("small250V","markSmall60V") or script=="pair":
            base,credit,*gains=terms
            assert margin==base+credit+min(gains,default=0)
            if name=="markSmall60V" and key[0].startswith("1"):assert base+credit>0
        elif terms:assert margin==sum(terms)
        assert tests>0
        data[key]=(tests,margin)
    assert blocks[block]==(len(data),sum(n for n,v in data.values()))
    split={k[0] for k,(_,v) in data.items() if v<=0}
    assert split==({"0BS2","0CS2","0DS2"} if block=="same112DV" else set())
    return data


def cover(tables):
    def names(name):return {k[0] for k in tables[name]}
    assert names("same112DV")==tags
    assert names("same112DV/dual180")=={"0BS2","0CS2"}
    assert names("closeSameDV/pair")=={"0DS2"}
    assert names("closeSameDV")=={"00","02","10","12"}
    assert names("bothDV")=={k+s for k in tags for s in "AB"}|{"3FS0C"}
    assert names("leftDV")==tags-{"3FS0"}
    assert set(tables["end3FS0"])==set(product("01","02","246",("0","4","10")))
    remaining=tags-{"3FS0"}
    for sub in ("end0BF","end3BC","endD"):
        names_here=names(sub)
        assert names_here<=remaining
        remaining-=names_here
    assert not remaining
    for v in ("B","C","F"):
        for i in "02":
            assert {k[1] for k in tables["end0BF"] if k[0]=="0"+v+"S"+i}==(
                {"0","1"} if v=="F" else {"0"})
    assert set(tables["end3BC"])==set(product(("3BS0","3CS0"),"02","246",("0","4","10")))
    assert set(tables["endD"])=={k for k in product(("0DS0","0DS2","3DS0"),
            "01","02","0246",("0","4","10")) if k[0][-1]!=k[3]}


def table():
    print("block comparisons tests further-splits min-positive-fast min-positive-signed")
    tables={}
    for name,(c,n) in blocks.items():
        a,b=[read(name,m) for m in ("fast","signed")]
        assert {k:w for k,(w,v) in a.items()}=={k:w for k,(w,v) in b.items()}
        tables[name]=a
        print(name,c,n,sum(v<=0 for w,v in a.values()),
              *(min(v for w,v in t.values() if v>0) for t in (a,b)))
    cover(tables)
    print("total",sum(c for c,n in blocks.values()),sum(n for c,n in blocks.values()))
    print("covered",*sorted(tags))


def jobs(paths,prices):
    for block in blocks:
        name,_,script=block.partition("/")
        for mode in ("fast","signed"):
            yield name,script or "check",(script+"-" if script else "")+mode,(*paths,"--"+mode)
        if script=="dual180":yield name,"audit180","audit180",()
        if script:continue
        args=()
        if name=="closeSameDV":args=(*paths,"--signed")
        if name in ("end3FS0","leftDV","end3BC","endD"):args=(*paths,"--fast")
        yield name,"audit","audit",args
        if name in ("small250V","markSmall60V"):
            yield name,"split","split",(*paths,"--signed")
        if name=="markSmall60V":yield name,"residues","residues",(*paths,"--signed")
        if prices and name in ("small250V","markSmall60V","same112DV","closeSameDV","bothDV","endD"):
            yield name,"review","review",(*paths,"--signed")


if __name__=="__main__":
    p=ArgumentParser(description=__doc__)
    p.add_argument("--full",nargs=2,type=Path,metavar=("NOTE25","UPDATE"))
    p.add_argument("--parallel",type=int,default=2)
    p.add_argument("--skip-prices",action="store_true",help="omit additional integrations")
    args=p.parse_args()
    table()
    if args.full:
        paths=tuple(x.resolve(strict=True) for x in args.full)
        # Reconstruct the supporting tables before using them as inputs.
        prereq=[("markSmall60V","support","support",(*paths,"--signed"))]
        prereq.extend(("same112DV","support","support"+k,(*paths,"--signed",k)) for k in ("BC","D"))
        for j in prereq:print("MATCH",verify(j),flush=True)
        tasks=list(jobs(paths,not args.skip_prices))
        tasks.sort(key=lambda t:(t[0]!="endD",t[1]!="review"))
        with ThreadPoolExecutor(max_workers=args.parallel) as pool:
            pending=[pool.submit(verify,t) for t in tasks]
            for f in as_completed(pending):print("MATCH",f.result(),flush=True)
        print("PASS",len(tasks)+len(prereq),"transcripts")
