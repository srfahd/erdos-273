"""Cross-check representative half, quarter and eighth prices on both sides."""
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from left126T import check as t
from columns280T.direct import direct


def samples():
    assert sys.argv[3:]==['--signed']
    t.core.tables(Path(sys.argv[1]))
    t.install()
    cert=t.base.certificates(t.here,t.tags)
    seen=set()
    for tag in t.tags:
        code=t.code_for(tag)
        for k,w in cert[tag]:
            if k[0]!='p':continue
            _,z,l,u,d,e,f,order=k
            if z>1 or l<2 or u%2 or 7*(1000-e)<3000:continue
            req=t.prev.request(k,code,t.cut)
            g=(70,210) if z else (70,)
            choices=[g+(420,)]
            if l>=3:
                choices.append(g+(280,))
                if not z:choices.append(g+(420,280))
            for group in choices:
                item=(l,group)
                if item in seen:continue
                seen.add(item)
                print(l,group,dict(direct(req,group)))
    assert len(seen)==9
    print("increments",517*len(seen))
    print("PASS")


if __name__=="__main__":
    samples()
