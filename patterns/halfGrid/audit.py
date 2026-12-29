"""Check the rank profiles, projections, and the 35-geometry index."""

if __package__:
    from . import check
else:
    import check
from halve70 import audit


if __name__=="__main__":
    cuts=check.cuts
    audit.run(cuts,check.source,check.here)
    for mode in ("fast","signed"):
        data=[]
        for directory in (check.t.here,check.here):
            lines=(directory/(mode+".txt")).read_text().splitlines()
            data.extend(x.split() for x in lines[1:])
        assert len(data)==280 and {(c,t) for c,t,*_ in data}=={
            (c,t) for c in check.t.all_cuts for t in check.t.tags}
        assert all(int(x[-1])==int(x[-3])+int(x[-2])>0 for x in data)
        print(mode,len(data),"tests",sum(int(x[2]) for x in data),
              "omitted",sum(int(x[3]) for x in data),
              "minimum",*min((int(x[-1]),x[0],x[1]) for x in data))
