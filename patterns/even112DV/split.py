"""Replay each forbidden placement through the ordinary maximum."""
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
if __package__:
    from . import check as m
else:
    import check as m


def run():
    assert sys.argv[3:]==["--signed"]
    note,update=map(Path,sys.argv[1:3])
    core=m.core
    core.tables(note)
    bounds=core.revised(note,update)
    m.install()
    source=(m.here/"signed.txt").read_text().splitlines()
    print("case gains[first or last three, or all]")
    extra=0
    for (tag,cert),line in zip(m.weights(),source[1:],strict=True):
        name,num,base,credit,*gains,minimum=line.split()
        assert name==tag
        targets=(240,330,378,198,462,336)
        if tag[0]=="0":targets=targets[:3] if len(tag)==4 else targets[3:]
        assert len(gains)==len(targets)
        code=m.code_for(tag)
        keys=[(k,v) for k,v in cert if k[0]=="p"]
        jobs={r:m.price(r) for r in {m.request(k,code,m.cut) for k,v in keys}}
        prior=core.allowed
        margins=[]
        for target,gain in zip(targets,gains,strict=True):
            def filtered(label,r,c,u,geometry):
                if label!=target:return prior(label,r,c,u,geometry)
                if label==336:return r%4!=0 or r%3!=1
                if label==240:return bool(r%2)
                return r%2==1 or r%3!=1
            try:
                core.allowed=filtered
                n,val=core.check(code,m.cut,None,cert,bounds,jobs)
            finally:
                core.allowed=prior
            assert n==int(num)
            delta=val-int(base)-int(gain)
            assert delta in (0,1)
            extra+=delta
            margins.append(val+int(credit))
        assert min(margins)>=int(minimum)>0
        print(tag,*margins,flush=True)
    print("one unit recovered",extra)
    print("PASS")


if __name__=="__main__":
    run()
