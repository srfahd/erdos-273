"""Assemble the numerical rows and four logical tests and check the residual."""
from pathlib import Path
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
from proper111.residual import axes, addresses, read
from batch111.screen import matrix, split, bitsets, narrow


def rows():
    allowed={str(m):set(values) for m,values in axes.items()}
    for tag,cuts in read():
        template=cuts[0]["gain"]
        assert set(template)==set(allowed)
        def rule(source,threshold,hit):
            gains={m:{v:int(hit(m,v)) for v in column} for m,column in template.items()}
            return dict(source=source,base=1-threshold,gain=gains)
        yield tag,cuts+[
            rule("proper111",1,lambda m,v:v not in allowed[m]),
            rule("fifth180V",1,lambda m,v:m=="180" and v=="*"),
            rule("closeBothV",2,lambda m,v:m in ("180","270") and v=="1"),
            rule("cross180V",2,lambda m,v:(m=="180" and v=="1") or (m=="270" and v=="0")),
        ]


def survivors(cuts):
    axes0=cuts[0]["gain"]
    stride=1
    index={}
    for m,column in axes0.items():
        index[int(m)]={v:i*stride for i,v in enumerate(column)}
        stride*=len(column)
    assert stride==11809800
    for a in addresses():
        if a[180]!="0":
            continue
        yield sum(index[m][v] for m,v in a.items())


def indices(masks,width):
    for j,bits in enumerate(masks):
        while bits:
            bit=bits&-bits
            yield j*width+bit.bit_length()-1
            bits^=bit


def check(cases):
    print("domain tuples after-numerical after-placements after-exterior after-pair after-cross")
    totals=[0]*5
    for tag,cuts in cases.items():
        exact=matrix(cuts)
        _,width,n=split(exact)
        masks=list(bitsets(exact))
        assert masks==list(bitsets(list(narrow(exact))))
        counts=[sum(map(int.bit_count,b)) for b in masks]
        assert sum(counts)==n
        record=[n]+[sum(counts[-i:]) for i in range(5,0,-1)]
        assert record[2:]==[576,384,288,192]
        assert sorted(indices(masks[-1],width))==sorted(survivors(cuts))
        print(tag,*record)
        totals=[x+y for x,y in zip(totals,record[1:],strict=True)]
    assert totals[1:]==[4032,2688,2016,1344]
    print("total",len(cases)*n,*totals)
    print("PASS")


if __name__=="__main__":
    cases=dict(rows())
    if len(sys.argv)>1:
        assert len(sys.argv)==2
        Path(sys.argv[1]).write_text(json.dumps(cases)+"\n")
    check(cases)
