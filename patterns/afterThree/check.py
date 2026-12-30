"""Audit transcript totals, the extra cases and the small arithmetic in the corollaries."""
from collections import Counter
from itertools import product
from math import isqrt, lcm
from pathlib import Path
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parents[1]


def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))


def cases():
    ordinary={f"{bits}-{name}" for bits in ("101","111")
              for name in ("even250","even270","out330","even420")}
    found={"try023":{f"{bits}-even420q{q}" for bits in ("101","111") for q in (0,1,3)}}
    triples=set()
    for bits,missing,r in product(("101","111"),range(4),range(4)):
        if missing==1:continue
        if missing==0:
            missing=2
            if r%2==0:r=2-r
        if missing==3 and r==2:r=0
        mask="".join(str(q) for q in range(4) if q!=missing)
        triples.add(f"{bits}-{mask}-{r}")
    found["full420"]=triples
    found["spot40"]={f"{i:03b}-{z}" for i in range(8) for z in range(2)}
    found["spot240"]={f"{i:03b}-49" for i in range(7)}|{
        "111-09","111-19","111-30","111-33"}
    return found,ordinary


def read(folder,mode):
    header,*rows=(root/folder/(mode+".txt")).read_text().splitlines()
    assert header in ("case tests grouped base credit margin","case tests base credit margin")
    data={}
    for line in rows:
        tag,n,*mid,b,c,floor=line.split()
        assert tag not in data and int(n)>0 and int(b)+int(c)==int(floor)
        data[tag]=int(n),int(floor)
    return data


def run():
    assert lcm(40,6,16)==240 and lcm(420,600)==4200
    assert all(prime(n+1) for n in (240,400,600,700,1050,1200,4200))
    assert all(4200%n==0 for n in (700,1050,4200))
    print("group tables comparisons tests")
    totals=Counter()
    for folder in ("close111","close13","closeCross"):
        cwd=root/folder
        out=subprocess.check_output([sys.executable,"-B","cases.py"],cwd=cwd)
        assert out==(cwd/"cases.txt").read_bytes()
        line,=[r for r in out.decode().splitlines() if r.startswith("total ")]
        tables,count,tests,grouped=map(int,line.split()[1:])
        totals.update(tables=tables,count=count,tests=tests)
        print(folder,tables,count,tests)
    found,diagnostics=cases()
    for folder,tags in found.items():
        negative=diagnostics if folder=="try023" else set()
        for mode in ("fast","signed"):
            data=read(folder,mode)
            assert set(data)==tags|negative
            assert all(data[tag][1]>0 for tag in tags)
            assert all(data[tag][1]<0 for tag in negative)
            counts={tag:n for tag,(n,m) in data.items()}
            if mode=="fast":saved=counts
            assert counts==saved
        tests=sum(counts[t] for t in tags)
        totals.update(tables=1,count=len(tags),tests=tests)
        print(folder,1,len(tags),tests)
        if negative:
            print("diagnostic only",len(negative),sum(counts[t] for t in negative))
    print("positive",totals["tables"],totals["count"],totals["tests"])
    print("PASS")


if __name__=="__main__":
    run()
