"""Directly impose one simultaneous placement of all twelve labels per tag."""
from pathlib import Path
import gzip
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
if __package__:
    from . import export as joint
else:
    import export as joint
m=joint.m
where=Path(__file__).resolve().parent


def verify():
    assert sys.argv[3:]==["--signed"]
    m.install()
    m.six.positions=joint.position
    m.six.cell=joint.cell
    note,update=map(Path,sys.argv[1:3])
    m.core.tables(note)
    bounds=m.core.revised(note,update)
    claims=json.loads((where/"cuts.json").read_text())
    weights=dict(m.weights())
    with gzip.open(where/"more.gz") as stream:
        more=json.load(stream)
    assert list(claims)==list(joint.first.tags) and len(claims)==12
    print("tag source quarter280 eighth336 sum direct extra")
    for j,(tag,rows) in enumerate(claims.items()):
        code=m.code_for(tag)
        key=tag.replace("C","B")
        h=j%3
        cert=(weights[tag],more["p"][key],more["q"][key])[h]
        row=rows[h]
        assert row["source"]==("placements","p","q")[h]
        pairs=row["gain"]["quarter280-eighth336"]
        q,i=map(int,list(pairs)[j%6])
        assert q in (0,2) and i in (0,2,4,6) and i!=code[-4]
        local=(*code[:14],(q,i),*code[14:])
        estimate=row["base"]+pairs[str(q)+str(i)]
        forced={280:(8,2*q),336:(16,2*i)}
        for k,n in enumerate(joint.axes):
            if n in forced:continue
            axis=row["gain"][str(n)]
            addr=list(axis)[(j+k)%len(axis)]
            estimate+=axis[addr]
            forced[n]=(joint.axes[n],int(addr))
        assert set(forced)==set(joint.axes) and len(forced)==12

        def select(n,r,code,u,c):
            if not m.allowed(n,r,code,u,c):return False
            if n in joint.first.support():
                d,opts=joint.first.support()[n]
                if r%d not in opts:return False
            if n not in forced:return True
            d,addr=forced[n]
            return r%d==addr

        m.core.allowed=select
        tests=[(k,v) for k,v in cert if k[0]=="p"]
        jobs={r:m.price(r) for r in {m.request(k,local,m.cut) for k,v in tests}}
        credit=sum(v*m.t.envelope(z,l,u,(d,e,f),local)[3]
                   for (_,z,l,u,d,e,f,order),v in tests)

        def report(prices,w,gap):
            actual=(gap+credit)*10**13//w
            # The export floors the base and twelve gains separately.
            assert 0<=actual-estimate<=12
            print(tag,row["source"],q,i,estimate,actual,actual-estimate,flush=True)

        m.core.check(local,m.cut,None,cert,bounds,jobs,report=report)
    print("PASS")


if __name__=="__main__":
    verify()
