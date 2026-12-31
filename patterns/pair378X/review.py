"""Price direct strips at the union boundary and integrate clipped tests."""
from collections import Counter
from pathlib import Path
import sys
if not __debug__:raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from small280V import review as clipped


from end0BCDV.review import direct,combines
class Clip:
    core=check.core
    @staticmethod
    def price(original):
        return check.price((False,original))


def run():
    assert sys.argv[3:]==["--signed"]
    check.core.tables(Path(sys.argv[1]))
    check.install()
    clipped.m=Clip
    union,clips=Counter(),Counter()
    merged,seen=set(),set()
    tests=nm=nc=0
    groups=Counter()
    for tag,cert in check.weights():
        code=check.code_for(tag)
        for key,v in cert:
            if key[0]!='p':continue
            _,z,l,u,d,e,f,order=key
            tests+=1
            req=check.request(key,code,check.cut)
            flag,original=req
            width,fixed,(region,depths,job)=original
            assert flag==combines(tag[:5]+'0'+tag[5:7],z,l,u) and z==region
            if flag:
                nm+=1
                assert job[2]==tuple(order) and job[1]==(d,e,f)
                if req not in merged:
                    union.update(direct(l,req))
                    groups[flag]+=1
                    if tag[1] in 'DF':assert job[3][0]==job[3][1]
                    if job[3][0]!=job[3][1]:groups[2]+=1
                    merged.add(req)
            if not z and l>=3 and u%4==1:
                assert width==88 and fixed==(10,30,40,60,100,150,250)+(270,)*(tag[1] in 'DF')
                nc+=1
                index=(l,u,d,e,f,tuple(order),original)
                if index not in seen:
                    clips.update(clipped.integrate(key,original))
                    seen.add(index)
            else:assert not width and not fixed
    print("tests",tests,"unique union types",groups[1],"variable",groups[2])
    for name,n,k,r in (("combined",nm,len(merged),union),("clipped",nc,len(seen),clips)):
        assert sum(r.values())==517*k
        print(name,n,"distinct",k,"prices",sum(r.values()),"rounded excess",sorted(r.items()))
    print("PASS")


if __name__=="__main__":run()
