"""Replay the eight cases for even 112, and optionally the result at 330."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor,as_completed
from itertools import product
from pathlib import Path
import sys
if not __debug__:raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
from common111V.replay import verify

blocks={
    "small250V":(15,1808),"exterior60V":(12,1344),"parity60V":(12,1422),
    "quarter420DV":(30,2289),"half112DV":(60,6593),"even112DV":(48,4526),
    "restore112DV":(28,3357),"loc396DV":(8,500),"slot336DV":(4,488),
    "gain112DV":(9,1179),"end3BCDV":(12,1467),"end0BCDV":(112,13384),
    "end0DDV":(60,6990)
}
extra={"odd330X":(32,3966)}


def read(name,mode):
    rows=(root/name/(mode+".txt")).read_text().splitlines()
    result={}
    if name=="restore112DV":
        assert rows[-1]=="PASS"
        for row in rows[1:]:
            stage,key,*vals=row.split()
            if stage not in ("S","W","M"):break
            n,b,c,v=map(int,vals[:4])
            assert b+c==v and n>0
            if stage=="S":
                assert (v>0)==(key[0]=="1")
                if v<=0:assert {"432","576","1152"}<=set(vals[vals.index("required")+1:])
            else:assert v>0
            assert key+stage not in result
            result[key+stage]=n
    else:
        for row in rows[1:]:
            key,*vals=row.split()
            n,*terms,v=map(int,vals)
            assert n>0 and v>0 and key not in result
            if name in ("small250V","even112DV"):
                b,c,*gain=terms
                assert v==b+c+min(gain,default=0)
            elif terms:assert sum(terms)==v
            result[key]=n
    assert (len(result),sum(result.values()))==(blocks|extra)[name],name
    return result


def table(include):
    tables={}
    print("block comparisons tests")
    totals=[0,0]
    for name,(n,count) in (blocks|extra if include else blocks).items():
        a=read(name,"fast")
        assert a==read(name,"signed")
        tables[name]=set(a)
        totals[0]+=n
        totals[1]+=count
        print(name,n,count)
    def cross(*axes):return {"".join(t) for t in product(*axes)}
    parents=cross("03","BCDF",("L9",))
    all12=parents|cross("1","BCDF",("L9",))
    assert tables["even112DV"]==all12|cross("0","BCDF",("L9",),"012345678")
    assert tables["restore112DV"]==cross(all12,"S")|cross(parents,"WM")
    assert tables["loc396DV"]==parents
    assert tables["slot336DV"]==cross(("3FL9",),"0246")
    assert tables["gain112DV"]==cross(("3DL9",),"012","012")
    assert tables["end3BCDV"]==cross("3","BC",("L9",),"01","012")
    pairs={"00","01","10","11","21"}  # (y,e) after exchanging thirds 1 and 2
    assert tables["end0BCDV"]=={"0"+d+"L9"+y+u+e+h
          for d,y,u,e,h in product("BC","012","01234","012","01")
          if (d=="B" and y+e in pairs and u in "0312") or (d=="C" and u in "0142")}
    assert tables["end0DDV"]=={"0"+d+"L9"+p[0]+u+p[1]+h
          for d,p,u,h in product("DF",pairs,"012","01")}
    for name in ("slot336DV","gain112DV","end3BCDV","end0BCDV","end0DDV"):
        closed={k[:4] for k in tables[name]}
        assert closed<=parents
        parents-=closed
    assert not parents
    if include:
        assert tables["odd330X"]=={q+d+"L"+i+w for (q,i),d,w in product(
            ("00","02","10","30"),"BCDF","RS")}
    print("total",*totals)
    print("remaining",len(parents))
    print("PASS")


def jobs(paths,include):
    for name in (blocks|extra if include else blocks):
        for mode in ("fast","signed"):
            yield name,"check",mode,(*paths,"--"+mode)
        yield name,"audit","audit",()
        yield name,"review","review",(*paths,"--signed")
        if name in ("small250V","even112DV"):
            yield name,"split","split",(*paths,"--signed")
        if name=="end0BCDV":yield name,"transport","transport",()


if __name__=="__main__":
    p=ArgumentParser(description=__doc__)
    p.add_argument("--full",nargs=2,type=Path,metavar=("NOTE25","UPDATE"))
    p.add_argument("--parallel",type=int,default=2)
    p.add_argument("--with-330",action="store_true")
    args=p.parse_args()
    table(args.with_330)
    if args.full:
        paths=tuple(x.resolve(strict=True) for x in args.full)
        tasks=list(jobs(paths,args.with_330))
        tasks.sort(key=lambda t:(t[1]!="split",t[1]!="review",t[0]!="end0BCDV"))
        with ThreadPoolExecutor(max_workers=args.parallel) as pool:
            pending=[pool.submit(verify,t) for t in tasks]
            for f in as_completed(pending):print("MATCH",f.result(),flush=True)
        print("PASS",len(tasks),"transcripts")
