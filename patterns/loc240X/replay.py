"""Check the nine blocks following the placements of 270 and 336."""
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
    "thirdX":(42,5849),"meet5X":(42,5835),"row486X":(30,4347),
    "place180X":(45,6172),"restoreX":(39,5719),"pureInterX":(14,2436),
    "inside352X":(26,3689),"quarter352X":(7,832),"loc240X":(96,13589)
}


def read(name,mode):
    rows=(root/name/(mode+".txt")).read_text().splitlines()
    data={}
    if name=="restoreX":
        stages={}
        for line in rows[1:40]:
            stage,key,n,b,c,v,*rest=line.split()
            assert int(b)+int(c)==int(v) and int(n)>0 and stage in "GSF"
            if stage=="S":
                assert int(v)<0 and rest[0]=="loss" and int(rest[1])<24
                assert rest[2]=="small" and int(rest[3])>=5
                assert rest[4]=="private" and rest[6]=="required"
                assert {"432","576","1152","1296"}<=set(rest[7:])
                lower=int(rest[5])
            else:
                assert int(v)>0
                lower=int(rest[0])
            assert (key,stage) not in stages
            stages[key,stage]=lower
            data[stage+key]=(int(n),lower)
        for line in rows[40:-1]:
            if line.startswith("minima "):continue
            label,key,*values=line.split()
            a,b,c,s=map(int,values)
            assert label=="private" and [a,b,c]==[stages[key,k] for k in "GFS"]
            assert a+b+c==s and a>=669 and b>=569 and c>=372 and s>=1621
        assert rows[-2:]==["minima 669 569 372 1621","PASS"]
    else:
        assert rows[0]=="case tests base intersection margin"
        for line in rows[1:]:
            key,*values=line.split()
            n,b,c,v=map(int,values)
            assert n>0 and b+c==v and c>=0 and v>0 and key not in data
            data[key]=(n,v)
    assert (len(data),sum(n for n,v in data.values()))==blocks[name]
    return data


def cover(tables):
    q3=("0XL0","0XL2","3XL0")
    def names(name):return set(tables[name])
    def tags(*axes):return {"".join(x) for x in product(*axes)}
    five=tags(q3,"01")-{"3XL01"}
    assert names("meet5X")==tags(five,"AU","x","012")|tags(("3XL01",),"AU","XI","012")
    assert names("row486X")==tags(five,("x9",),"012")|tags(("3XL01",),("X9","I0","I2","I4","I6"),"012")
    small=tags(five,"OH",("x1",))|{"3XL01NX1","3XL01HI1","3XL01OI1"}
    assert names("restoreX")==tags("SGF",small)
    assert names("pureInterX")==tags("CP",{s for s in small if s[5]!="H"})
    thirds=set()
    place=set()
    for prefix,h,r in product(q3,"01",(0,4,6,10,11)):
        head=prefix+h
        mode={0:"D",4:"E",6:"R",10:"F",11:"A"}[r]
        if mode in "REF":
            slots="NI" if head=="3XL01" and mode=="F" else "U"
            place.update(tags((head,),(mode,),slots,"0" if r==6 else "012"))
        if head in ("0XL00","3XL00") and r:mode="C"
        slots="NI" if head=="3XL01" and r in (0,11) else "U"
        thirds.update(tags((head,),(mode,),slots,"012" if mode in "EF" else "0"))
    assert names("thirdX")==thirds and names("place180X")==place
    assert names("quarter352X")=={k+"0"+d+s+"0" for k,d in product(q3,"AD")
        for s in ("LS" if k+d=="0XL2D" else "W")}
    inside={"0XL01CN990","0XL01DN990","0XL21DN990","3XL01DS990","3XL01RS990"}
    inside.update(tags(("0XL21CN",),"0246",("90",)))
    inside.update(tags(("3XL01",),"CD","EO",("990",)))
    inside.update(tags(("3XL01",),"EF",("S99",),"012"))
    inside.update(tags(("3XL01AS",),("09","20","22","40","42","60","62"),"0"))
    assert names("inside352X")==inside
    assert names("loc240X")==tags(q3,"01","AD","01234567")


def table():
    print("block comparisons tests")
    tables={}
    for name,(c,n) in blocks.items():
        a,b=[read(name,m) for m in ("fast","signed")]
        assert {k:w for k,(w,v) in a.items()}=={k:w for k,(w,v) in b.items()}
        tables[name]=a
        print(name,c,n)
    cover(tables)
    print("total",sum(c for c,n in blocks.values()),sum(n for c,n in blocks.values()))
    print("PASS")


def jobs(paths,prices):
    for name in blocks:
        for mode in ("fast","signed"):
            yield name,"check",mode,(*paths,"--"+mode)
        yield name,"audit","audit",()
        if name=="loc240X":yield name,"transport","transport",()

        if prices and name!="pureInterX":yield name,"review","review",(*paths,"--signed")
        if prices and name in ("meet5X","row486X","pureInterX"):
            yield name,"price","price",(paths[0],"--signed")



if __name__=="__main__":
    p=ArgumentParser(description=__doc__)
    p.add_argument("--full",nargs=2,type=Path,metavar=("NOTE25","UPDATE"))
    p.add_argument("--parallel",type=int,default=2)
    p.add_argument("--skip-prices",action="store_true",help="omit additional integrations")
    args=p.parse_args()
    table()
    if args.full:
        paths=tuple(x.resolve(strict=True) for x in args.full)
        print("MATCH",verify(("supportX60V","check","signed",(*paths,"--signed"))),flush=True)
        tasks=list(jobs(paths,not args.skip_prices))
        tasks.sort(key=lambda t:(t[0]!="loc240X",t[1] not in ("price","review")))
        with ThreadPoolExecutor(max_workers=args.parallel) as pool:
            pending=[pool.submit(verify,t) for t in tasks]
            for f in as_completed(pending):print("MATCH",f.result(),flush=True)
        print("PASS",len(tasks)+1,"transcripts")
