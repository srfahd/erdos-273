"""Case coverage and reduced lower bounds for the two exclusions of A=02."""
from fractions import Fraction
from itertools import product
from pathlib import Path
import gzip
import json

if not __debug__:
    raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parents[1]


def enumerate_cases():
    place={f"omit-{m}" for m in (250,270,378,330,198,396)}
    ninth={"ninth-0","ninth-1"}
    first={f"even{m}" for m in (112,240,280,336,420)}
    halves={"q1","q3","r01"}
    groups={"place02":place,"left270":ninth,"even600":{"0","1","3"},
            "anchor02":first|{"even462"},"halves02":halves,
            "place111":place,"first270":ninth,"mirror02":first|halves,
            "mirror88":{f"{m}-{r}" for m in (462,600) for r in (0,1,3)}}
    for bits,folder in (("101","close02"),("111","close111")):
        cases=set()
        for q,v,h,r,d in product((0,2),range(2),range(2),range(4),range(3)):
            if (v,h)==(0,1):
                continue
            if q==2 and r in (0,2):
                r=2-r
            i=int(d!=0) if bits=="111" and (v,h,r)==(0,0,3) else 3
            cases.add(f"z{v}{h}-{r}-99-{i}")
        groups[folder]=cases
    return groups


def excess(cert):
    # In region 0, ninth zero, quarter 1 of 111 the sum at 5 is 1.048.
    mass=Fraction()
    weight=0
    for key,w in cert:
        if key[0]!="p":continue
        _,z,l,u,d,e,f,order=key
        weight+=w
        if z==0:
            copies=sum(t%4==1 for t in range(u,16,2**(l-1)))
            mass+=Fraction(w*48*copies,864*(1000-d))
    return mass*10**15//weight


def read(folder,tags,mode):
    header,*rows=(root/folder/(mode+".txt")).read_text().splitlines()
    assert header=="case tests grouped base credit margin"
    data={}
    for row in rows:
        tag,n,g,b,c,m=row.split()
        assert tag not in data and 0<int(n) and 0<=int(g)<=int(n)
        assert int(b)+int(c)==int(m)>0 and int(c)>=0
        data[tag]=int(n),int(g),int(b),int(c)
    assert set(data)==tags
    return data


def run():
    groups=enumerate_cases()
    with gzip.open(root/"close111/weights.gz") as stream:
        _,weights=json.load(stream)
    assert set(weights)==groups["close111"]
    print("table comparisons tests grouped reduced-fast reduced-signed")
    count=tests=paired=0
    for folder,tags in groups.items():
        minima=[]
        for mode in ("fast","signed"):
            data=read(folder,tags,mode)
            totals=sum(x[0] for x in data.values()),sum(x[1] for x in data.values())
            if mode=="fast":saved=totals
            assert totals==saved
            margins=[]
            for tag,(n,g,b,c) in data.items():
                extra=excess(weights[tag]) if folder=="close111" else 0
                assert 0<=extra<=c and b+extra>0
                margins.append(b+extra)
            minima.append(min(margins))
        print(folder,len(tags),*saved,*minima)
        count+=len(tags)
        tests+=saved[0]
        paired+=saved[1]
    print("total",len(groups),count,tests,paired)
    print("PASS")


if __name__=="__main__":
    run()
