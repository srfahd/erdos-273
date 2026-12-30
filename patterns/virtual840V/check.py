"""One or two labelled progressions modulo 840 in the large regions."""
from pathlib import Path
import sys
if not __debug__:raise RuntimeError("Enable assertions")
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from even420V import check

def allowed(m,r,code,u,c):
    if abs(m)==840:return r%2==0
    if m==280:return r%2==1
    return check.allowed(m,r,code,u,c)


def run(large):
    # The signs distinguish two labels with the same positive modulus 840.
    trans={420:840}
    if large:trans[280]=-840
    mixed=check.core.mixed
    assert mixed[420]==(2,1,1,1,0) and mixed[280]==(3,0,1,1,0)
    assert 840 not in mixed and -840 not in mixed
    old={m:mixed.pop(m) for m in trans}
    try:
        for i in trans.values():mixed[i]=(3,1,1,1,0)
        for tag,cert in check.weights():
            for k,v in cert:
                if k[0]=="p":k[-1]=[trans.get(m,m) for m in k[-1]]
            check.run(tag,bounds,cert)
    finally:
        for i in trans.values():del mixed[i]
        mixed.update(old)


if __name__=="__main__":
    note,update=map(Path,sys.argv[1:3])
    check.core.tables(note)
    bounds=check.core.revised(note,update)
    check.install()
    check.core.allowed=allowed
    assert sys.argv[3:] in (["--fast"],["--signed"])
    for large in (True,False):
        print("two labels at 840" if large else "one label at 840, small 280")
        run(large)
