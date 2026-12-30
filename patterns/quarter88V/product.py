"""Apply the joint restrictions to all seven products and recover both residuals."""
from collections import Counter
import json
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
from position180V.product import rows, addresses, indices, matrix, bitsets, split, narrow


def extend():
    for tag,cuts in rows():
        template=cuts[0]["gain"]
        def test(name,need,condition):
            gain={m:{v:int(condition(m,v)) for v in column} for m,column in template.items()}
            return dict(source=name,base=1-need,gain=gain)
        yield tag,cuts+[
            test("quarter3",1,lambda m,v:m=="112" and tag[-1]!="3"),
            test("meet180V",2,lambda m,v:(m=="270" and v=="1") or (m=="420" and v!="00")),
            test("right240V",2,lambda m,v:(m=="270" and v=="0") or (m=="240" and v!="0")),
        ]


def expected(tag,cuts):
    """Enumerate the smaller product without using any scores or GPU output."""
    if tag not in ("111-012-3","111-013-3"):
        return {}
    result={}
    for a in addresses():
        if a[180]!="0":
            continue
        if a[270]=="0" and a[240]!="0":
            continue
        if a[270]=="1" and a[420]!="00":
            continue
        i=0
        for axis,values in reversed(list(cuts[0]["gain"].items())):
            i=i*len(values)+list(values).index(a[int(axis)])
        assert i not in result
        result[i]=a[270]
    assert Counter(result.values())=={"0":48,"1":32}
    return result


def count(cases):
    print("domain tuples before-quarter after-quarter after-420 after-240 with-30 with-42")
    totals=[0]*7
    for tag,cuts in cases.items():
        exact=matrix(cuts)
        _,width,n=split(exact)
        masks=list(bitsets(exact))
        assert masks==list(bitsets(list(narrow(exact))))
        counts=[sum(map(int.bit_count,b)) for b in masks]
        assert sum(counts)==n
        record=[n]+[sum(counts[-i:]) for i in range(4,0,-1)]
        want=expected(tag,cuts)
        assert sorted(indices(masks[-1],width))==sorted(want)
        sides=Counter(want.values())
        record.extend([sides["0"],sides["1"]])
        print(tag,*record)
        totals=[x+y for x,y in zip(totals,record,strict=True)]
    assert totals==[82668600,1344,384,256,160,96,64]
    print("total",*totals)
    print("PASS")


if __name__=="__main__":
    cases=dict(extend())
    if len(sys.argv)>1:
        assert len(sys.argv)==2
        Path(sys.argv[1]).write_text(json.dumps(cases)+"\n")
    count(cases)
