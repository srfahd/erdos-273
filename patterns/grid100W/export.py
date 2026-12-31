"""Rebuild six or four rows per placement in the UWU and FWF screens."""
import gzip
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from rank100W import export as pilot
m=pilot.m


def position(z,t,j,k,params):
    q,path,d,p,s=params[-2]
    assert d in ("G","U")
    a,b,c,lost=m.m.position(z,t,j,k,(q+path+s,params[-1]))
    if z and j%3==int(p):
        c+=1
    r=0
    if not z and t%4!=int(s):
        if d=="U":
            lost+=1
        elif not j:
            r=40*lost
            lost=4
    return a-r,b,c,lost,r,z,0


def sources():
    with gzip.open(pilot.here/"weights.gz") as stream:
        seed=json.load(stream)
    spare,place,more=m.weights(),pilot.place.weights(),m.m.weights()
    for pattern in sorted(spare,key=lambda x:x!="30F10"):
        q,h,_,y,s=pattern
        refs=dict(spare=spare[pattern],place=place[q+h+"X9"+s],
                  group=more[q+"A"+s],left=more[q+h+s])
        for key,other,d in (("UWU","FWF","G"),("FWF","UWU","U")):
            first={name:seed[name] for name in (key,other)} if s=="0" else {}
            yield q+h+d+y+s,first|refs


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    pilot.core.tables(note)
    bounds=pilot.core.revised(note,update)
    m.install()
    m.six.positions=position
    data={}
    for tag,lists in sources():
        data[tag]=[pilot.compare(tag,cert,bounds,name) for name,cert in lists.items()]
    assert len(data)==70
    print(json.dumps(data,indent=1))
