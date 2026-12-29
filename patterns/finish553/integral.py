"""Recompute the mixed credit by exact integration on the comparison intervals.

Run from finish553 or finish101 with assertions enabled. Both packages must be
present. External tables and price evaluators are unnecessary for this check.
"""

from fractions import Fraction as F
from functools import cache
from pathlib import Path
import gzip
import json
import itertools

if not __debug__:
    raise RuntimeError("Enable assertions")


@cache
def calculate(tag,caps,i,j):
    # Mandatory lengths in region one, before 70, 210 and possibly 330.
    a=F(1,5)+F(1,125)+F(i%2,25)+F(i%4==1,5)
    b=F(1+(j%3==0)+(i%2==0)+(i%8==0),7)
    extra = int(tag=="G" and j%3==0)
    if tag.isdecimal():
        extra += int(j%3==1)+int(j%3==int(tag[1]) and i%2==int(tag[0]))
    c=F(2+(i%4==3)+(i==3)+extra,11)
    assert a<=F(4,5) and b<=F(4,7) and c<=F(6,11)
    d,e,f=(F(k,1000) for k in caps)
    v=F(1,5)/(1-d)
    U=min(F(1),(1-a)/(1-d))
    V=max(F(),(b-e)/(1-e))
    C=max(F(),(c-f)/(1-f))
    spare=max(0,d-a)
    w=v-min(F(4,25),spare)/(1-d)
    if 2<=7*(1-e):
        x=w
    else:
        x=v-min(F(4,25),max(0,spare-F(4,25)))/(1-d)
    assert 0<w<=x<=v<=U
    v330 = v if tag!="X" else F()
    stops = sorted({F(),w,x,v330,U})
    total=F()
    # Integrate P-P* exactly on the intervals where both counts are fixed.
    for lo,hi in zip(stops,stops[1:]):
        y=(lo+hi)/2
        B=b+F((y<w)+(y<x),7)
        D=c+F(y<v330,11)
        total+=(hi-lo)*(C*max(F(),(B-e)/(1-e))+V*max(F(),(D-f)/(1-f))-C*V)
    return total


def integrate(path,tag):
    rows=json.load(gzip.open(path))
    weight=sum(v for k,v in rows if k[0]=='p')
    credit=F()
    for k,v in rows:
        if k[:2]!=['p',1]:
            continue
        _,z,l,u,d,e,f,order=k
        for i,j in itertools.product(range(16),range(9)):
            if i%(1<<(l-1))==u:
                credit+=v*calculate(tag,(d,e,f),i,j)
    return credit*10**15//(864*weight)


def run(root):
    tags=("X","Y","G","Z","00","01","02","10","11","12")
    for cut in ("555T","553T"):
        work=root/("finish101" if cut=="555T" else "finish553")
        def table(mode):
            lines=(work/(mode+".txt")).read_text().splitlines()[1:]
            assert len(lines)==10
            return {k:int(c) for k,n,g,b,c,m in map(str.split,lines)}
        fast,signed=table("fast"),table("signed")
        assert fast==signed and set(fast)==set(tags)
        for tag in tags:
            folder=work if (work/(tag+".gz")).exists() else root/"finish101"
            val=integrate(folder/(tag+".gz"),tag)
            assert val==fast[tag]
            print(cut,tag,val)
    print("PASS")


if __name__=="__main__":
    run(Path(__file__).resolve().parents[1])
