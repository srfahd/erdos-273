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
    assert [int(n) for n in source[0].split()[4:-1]]==[198,462,336,420,280,240,352]
    print("case 198 462 336 420 280 240 352")
    extra=0
    for (tag,cert),line in zip(m.weights().items(),source[1:],strict=True):
        name,num,base,credit,*gains,minimum=line.split()
        assert name==tag and len(gains)==7
        code=m.code_for(tag)
        keys=[(k,v) for k,v in cert if k[0]=="p"]
        jobs={r:m.price(r) for r in {m.request(k,code,m.cut) for k,v in keys}}
        prior=core.allowed
        margins=[]
        for target,gain in zip((198,462,336,420,280,240,352),gains,strict=True):
            def filtered(label,r,c,u,geometry):
                if label!=target:return prior(label,r,c,u,geometry)
                if not prior(label,r,c,u,geometry):return False
                if label==240:return r%3!=0
                if label==352:return r%8!=6
                if label==280:return r%4!=0
                if label in (336,420) and r%4!=0:return True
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
