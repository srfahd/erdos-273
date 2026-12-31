"""Reconstruct the five placements, physical cells and intersection credits."""
if not __debug__:raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from quarterX import audit as previous
from quarterX.review import combines
octets,stats=previous.octets,previous.stats


def run():
    check.install()
    previous.check=check
    octets.geometry=previous.previous.geometry
    octets.check=check.t
    octets.direct=previous.direct
    pending={q+"XL"+i+h+y+w for q,i in ("00","02","30") for h in "01"
             if q+h!="31" for y in "012" for w in "012" if y!=w}
    assert len(pending)==30
    expected=[]
    for tag,cert in check.weights():
        code=check.code_for(tag)
        previous.addresses(tag,code)
        pending.remove(tag)
        octets.counts=lambda z,t,j,slot:previous.counts(z,t,j,tag)
        keys=[key for key,v in cert if key[0]=="p"]
        count=0
        for key in keys:
            _,z,l,u,d,e,f,order=key
            stats["cells"]+=octets.compare(z,l,u,(d,e,f),code)
            flag,(w,fixed,(region,depths,job))=check.request(key,code,check.cut)
            assert flag==combines(tag,z,l,u)
            count+=int(flag)
            if not z and l>=3 and u%4==1:
                assert not flag
                assert w==88 and fixed==(10,30,40,60,100,150,250)
                assert not depths and order[-1]==70
                stats["clipped"]+=1
        expected.append((tag,len(keys),count))
    assert not pending
    print("cases",len(expected),"tests",sum(n for k,n,p in expected),
          "combined",sum(p for k,n,p in expected))
    for k,n in sorted(stats.items()):print(k,n)
    for mode in ("fast","signed"):
        rows=[line.split() for line in (check.here/(mode+".txt")).read_text().splitlines()[1:]]
        assert expected==[(k,int(n),int(p)) for k,n,p,b,c,v in rows]
        assert all(int(b)+int(c)==int(v) for k,n,p,b,c,v in rows)
        margin=min(int(v) for k,n,p,b,c,v in rows)
        print(mode,margin)
        assert margin>0
    print("PASS")


if __name__=="__main__":run()
