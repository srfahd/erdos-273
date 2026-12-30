"""Recompute the averaged prices by splitting binary and ternary rank-one strips."""
from pathlib import Path
from collections import Counter
import gzip,json,sys

if __package__:
    from . import check as t
else:
    import check as t
from all270 import signed as calc

if not __debug__:
    raise RuntimeError("Enable assertions")


def direct(req):
    absent,depths,ternary,job=req
    shape,caps,order,bands=job
    assert len(absent)==1 and max(len(depths),len(ternary))==2 and order[-1]==absent[0]
    scale,ev=calc.events(shape,bands)
    assert t.core.mixed is calc.mixed
    # Insert a threshold inside each interpolated rank. The discount
    # affects the same list on all pieces of the split rectangle.
    def parts(v,choices):
        if len(choices)==1:return (v,)
        if v==1:return (1,2)
        return (v+1,)
    data=[]
    for a,b,n,x in zip(*[ev[i::4] for i in range(4)]):
        cells=[(i,j) for i in parts(a,depths) for j in parts(b,ternary)]
        count=len(cells)
        assert n%count==0 and 0<=x<=n
        for p,(i,j) in enumerate(cells):
            data.extend((i,j,n//count,(x+p)//count))
    cells=(calc.c_int64*len(data))(*data)
    def row(m):
        a,b,i,j,k=calc.mixed[m]
        if m in absent:a=99
        elif m in (150,210):
            a=2 if len(depths)==2 else depths[0]
            b=2 if len(ternary)==2 else 1
        else:
            a+=int(a>1 and len(depths)>1)
            b+=int(b>1 and len(ternary)>1)
        return a,b,i,j,k
    labels=(calc.c_int*(5*len(order)))(*(v for m in order for v in row(m)))
    result=(calc.c_int64*(2*len(order)))()
    assert not calc.price(*caps,labels,len(cells)//4,cells,result)
    raw=bytes(result)
    unit=calc.area*scale*78125*117649*161051
    for d in caps:unit*=1000-d
    got=t.price(req)
    diffs=Counter()
    for i,m in enumerate(order):
        val=int.from_bytes(raw[i*16:(i+1)*16],sys.byteorder,signed=True)
        assert val>=0
        actual=(val*calc.S+unit-1)//unit
        # Upward rounding before averaging can cost one further unit.
        assert got[m] in (actual,actual+1)
        diffs[got[m]-actual]+=1
    return diffs


def run():
    assert sys.argv[3:]==["--signed"]
    t.core.tables(Path(sys.argv[1]))
    t.install()
    files=sorted(t.here.glob("*.gz"))
    assert {src.stem for src in files}==set(t.tags)
    seen=set()
    by=Counter()
    diffs=Counter()
    for src in files:
        tag=src.stem
        code=t.code_for(tag)
        for key,w in json.load(gzip.open(src)):
            if key[0]!="p":continue
            _,z,l,u,*rest=key
            req=t.request(key,code,t.cut)
            masks=tag.split("-")[1:]
            assert (req[1]==(1,2))==(z<2 and l==1 and len(masks[z])==3)
            if len(req[1])==len(req[2])==1:continue
            if len(req[1])==len(req[2])==2:by["joint"]+=1
            assert req[0]==((210,150)[z],)
            by[z]+=1
            if req not in seen:
                seen.add(req)
                diffs+=direct(req)
    print("files",len(files),"averages",by[0],by[1],"joint",by["joint"],"distinct",len(seen))
    print("exact",diffs[0],"rounded up by one",diffs[1])
    print("PASS")


if __name__=="__main__":
    run()
