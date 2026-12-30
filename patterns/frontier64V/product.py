"""Join the region restrictions, check the exact masks and export all addresses."""
from collections import Counter
import json
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
from position180V.product import addresses, axes, indices, matrix, bitsets, split, narrow
from quarter88V.product import extend


def rows():
    for tag,cuts in extend():
        def require(label,value,source):
            gain={m:{v:int(m==label and v!=value) for v in column}
                  for m,column in cuts[0]["gain"].items()}
            return dict(source=source,base=0,gain=gain)
        yield tag,cuts+[require("240","0","late240V+right240V"),
                        require("336","1","force336V+high336V")]


def expected(tag,cuts):
    """Use only the small product and the implications of the regional proofs."""
    if tag not in ("111-012-3","111-013-3"):
        return {}
    result={}
    for a in addresses():
        if a[180]!="0" or a[240]!="0" or a[336]!="1":
            continue
        if a[270]=="1" and a[420]!="00":
            continue
        i=0
        for axis,values in reversed(list(cuts[0]["gain"].items())):
            i=i*len(values)+list(values).index(a[int(axis)])
        assert i not in result
        result[i]=a
    assert Counter(a[270] for a in result.values())=={"0":24,"1":8}
    return result


def count(cases,output=None):
    print("domain tuples before after-240 after-336 with-30 with-42")
    totals=[0]*6
    lines=[" ".join(map(str,("domain","index",*axes)))]
    for tag,cuts in cases.items():
        exact=matrix(cuts)
        _,width,n=split(exact)
        masks=list(bitsets(exact))
        assert masks==list(bitsets(list(narrow(exact))))
        counts=[sum(map(int.bit_count,b)) for b in masks]
        assert sum(counts)==n
        record=[n]+[sum(counts[-i:]) for i in range(3,0,-1)]
        want=expected(tag,cuts)
        assert sorted(indices(masks[-1],width))==sorted(want)
        sides=Counter(a[270] for a in want.values())
        for i,a in sorted(want.items()):
            lines.append(" ".join([tag,str(i),*(a[m] for m in axes)]))
        record.extend([sides["0"],sides["1"]])
        print(tag,*record)
        totals=[x+y for x,y in zip(totals,record,strict=True)]
    assert totals==[82668600,160,128,64,48,16]
    assert len(lines)==65
    if output:
        Path(output).write_text("\n".join(lines)+"\n")
    print("total",*totals)
    print("PASS")


if __name__=="__main__":
    cases=dict(rows())
    if len(sys.argv)>1:
        assert len(sys.argv)<=3
        Path(sys.argv[1]).write_text(json.dumps(cases)+"\n")
    count(cases,sys.argv[2] if len(sys.argv)==3 else None)
