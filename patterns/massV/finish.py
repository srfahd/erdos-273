"""Split on 150 and move nine absent labels to the end of the price orders."""
from pathlib import Path
import sys
if __package__:
    from . import limits
else:
    import limits
check=limits.check
t,core=check.t,check.core
original=t.prev.positions

if not __debug__:
    raise RuntimeError("Enable assertions")


def install(side,absent):
    def positions(z,q,bits):
        a,b,c=original(z,q,bits)
        return a+40*(z==side),b,c

    def allowed(m,r,code,u,c):
        if m==150:return r%6==4*side
        return t.allowed(m,r,code,u,c)

    def request(k,code,cut):
        shape,caps,order,bands=check.request(k,code,cut)
        perm=tuple(sorted(order,key=lambda m:m in absent))
        assert set(perm[-9:])==absent and tuple(m for m in order if m not in absent)==perm[:-9]
        return shape,caps,perm,bands

    assert len(absent)==9 and absent<=set(check.special)
    assert core.factors is t.prev.factors
    t.prev.positions=positions
    t.prev.factors.cache_clear()
    core.allowed=allowed
    core.request=request


def run(bounds,mode):
    weights=t.overrides()
    todo=list(limits.residual(limits.read(mode)))
    assert len(todo)==13
    total=0
    margins=[]
    print("geometry case region150 tests margin nine absent")
    for cut,tag,group in todo:
        cert=t.certs(cut,weights)[tag]
        code=t.prev.code_for(tag)
        for side in (0,1):
            install(side,set(group))
            req={core.request(k,code,cut) for k,v in cert if k[0]=="p"}
            prices={r:core.task(r)|dict.fromkeys(group,0) for r in req}
            n,margin=core.check(code,cut,None,cert,bounds,prices)
            print(cut,tag,side,n,margin,*group,flush=True)
            assert margin>0
            margins.append(margin)
            total+=n
    print("comparisons",len(margins),"tests",total,"minimum",min(margins))
    print("PASS")


if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    run(core.revised(note,update),sys.argv[3][2:])
