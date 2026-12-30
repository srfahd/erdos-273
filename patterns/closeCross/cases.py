"""Reconstruct the crossing masks, placements and smaller sufficient credits."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import gzip
import json

if not __debug__:
    raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parents[1]


def enumerate_cases():
    # The swap needed to normalize A acts on 88 and 280 together.
    starts=set()
    final=set()
    before=0
    for bits,even,odd,i,v,h,r,d in product(("101","111"),(0,2),(1,3),(0,2),
                                           range(2),range(2),range(4),range(3)):
        if v==0 and h==1:continue
        before+=1
        if even==2:
            i=2-i
            if r in (0,2):r=2-r
        prefix=f"{bits}-0{odd}"
        starts.add(prefix)
        j=int(d!=0) if prefix=="111-03" and (v,h,r)==(0,0,3) else 3
        final.add(f"{prefix}-{i}-{v}{h}-{r}-{j}")
    assert before==576
    return {
        "placeCross":{f"{p}-omit-{m}" for p in starts for m in (250,270,330,378,198,396)}
                     |{f"{p}-ninth-{t}" for p in starts for t in (0,1)},
        "parityCross":{f"{p}-{m}" for p in starts for m in (112,240,280,336,420,462)},
        "halvesCross":{f"{p}-{x}" for p in starts for x in ("q1","q3","r01")},
        "cross600":starts,
        "closeCross":final,
    }


def reduced(tag,cert):
    bits,a,*rest=tag.split("-")
    total=Q()
    weight=0
    for key,w in cert:
        if key[0]!="p":continue
        _,z,l,u,d,e,f,order=key
        weight+=w
        ts=range(u,16,2**(l-1))
        if z==0 and bits=="111":
            excess=48+40*int("1" in a)
            total+=Q(w*excess*sum(t%4==1 for t in ts),864*(1000-d))
        if z==1 and rest:
            # Keep the compulsory columns of 42, 28 and 126, ignoring 378.
            # At 11 keep 22, 66, 88 and the possible extra column of 330.
            r=int(rest[2])
            for t in ts:
                c0=2+int(t%4==r)
                for j in range(9):
                    c=c0+int(j%3==int(rest[3]))
                    rise=max(0,1000*(c+1)-11*f)-max(0,1000*c-11*f)
                    b=1+int(t%2==0)+int(j%3==0)
                    B=Q(max(0,1000*b-7*e),7*(1000-e))
                    L=208+40*(t%2)+200*(t%4==1)
                    U=1-Q(max(0,L-d),1000-d)
                    C=Q(max(0,1000*c-11*f),11*(1000-f))
                    i,v,_,_=rest
                    n=min(6-b,2+int(t%4==int(i))+int(v[0]=="1" and t%2==int(v[1])))
                    W=Q(200-min(160,max(0,d-L)),1000-d)
                    Bn=Q(max(0,1000*(b+n)-7*e),7*(1000-e))
                    total+=w*C*W*(Bn-B)/864
                    total+=w*U*B*C/864
                    total+=w*B*Q(200,1000-d)*Q(rise,11*(1000-f))/864
    return total*10**15//weight


def run():
    tables=enumerate_cases()
    sums=[0,0,0]
    print("table comparisons tests grouped reduced-fast reduced-signed")
    for folder,tags in tables.items():
        p=root/folder
        with gzip.open(p/"weights.gz") as stream:
            _,weights=json.load(stream)
        assert set(weights)==tags
        extra={tag:reduced(tag,weights[tag]) if folder in ("cross600","closeCross") else 0
               for tag in tags}
        minima=[]
        for mode in ("fast","signed"):
            head,*rows=(p/(mode+".txt")).read_text().splitlines()
            assert head=="case tests grouped base credit margin"
            cases={}
            floors={}
            for row in rows:
                tag,n,g,b,c,m=row.split()
                assert tag not in cases and 0<=int(g)<=int(n) and int(n)>0
                cases[tag]=int(n),int(g)
                assert int(b)+int(c)==int(m)>0 and 0<=extra[tag]<=int(c)
                floors[tag]=int(b)+extra[tag]
                assert floors[tag]>0,(tag,b,extra[tag])
            if mode=="fast":saved=cases
            assert set(cases)==tags and cases==saved
            minima.append(min(floors.values()))
        totals=(len(tags),*map(sum,zip(*cases.values())))
        print(folder,*totals,*minima)
        sums=[x+y for x,y in zip(sums,totals)]
    print("total",len(tables),*sums)
    print("PASS")


if __name__=="__main__":
    run()
