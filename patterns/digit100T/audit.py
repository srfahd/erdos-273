"""Audit all 81 simultaneous addresses and check shortened comparison intervals."""
from fractions import Fraction as Q
from functools import cache
from itertools import product
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from joint378.audit import compare as ranks
from share100T import audit as basic
from half280T import audit as joint

@cache
def physical(tag,z,t,j,k):
    if tag in check.special:
        data=joint.physical(tag+"-0",z,t,j,k)
    else:
        data=basic.physical(tag,z,t,j,k//9)
    loss=int(t%4 in (1,3))
    if z==0 and t%4==1:
        assert data[0]>=840
    return *data[:4],loss

def project(tag):
    special=tag in check.special
    c=check.code_for(tag)
    g=joint.check if special else basic.check
    name=tag+"-0" if special else tag
    core=check.base.core
    from math import gcd
    for m in set(core.mixed)|set(core.domain(check.cut)[0][1]):
        for i in range(gcd(m,144)):
            expected=g.allowed(name,m,i,g.code_for(name),None,check.cut)
            assert expected==check.allowed(tag,m,i,c,None,check.cut)
    return (joint if special else basic).project(name)

def run():
    assert sys.argv[3:]==['--signed']
    check.base.core.tables(Path(sys.argv[1]))
    check.install()
    view=type("Profile",(),dict(code_for=check.code_for,cell=check.basic.bound,b=check.joint.prev.b))
    weights=check.certificates()
    assert set(weights)=={f"{q}-{v}" for q in (0,1,3) for v in ("00","10","11")}
    totals={}
    residues=0
    ks=tuple(range(81))
    for tag in check.tags:
        residues+=project(tag)
        code=check.code_for(tag)
        n=grouped=weight=0
        credit=Q()
        for key,w in weights[tag]:
            if key[0]!='p':continue
            n+=1
            _,z,l,u,d,e,f,order=key
            if z==1 and 7*(1000-e)>=2000:grouped+=1
            weight+=w
            caps=d,e,f
            credit+=w*ranks(view,physical,ks,z,l,u,caps,tag)
            if z<2:
                for t,j,k in product(range(u,16,2**(l-1)),range(9),ks if z else (9,)):
                    data=physical(tag,z,t,j,k)
                    assert check.position(z,t,j,k,code[7:])==data
                    basic.compare(z,caps,*data)
        totals[tag]=n,grouped,credit*10**15//weight
    print("residues",residues,"physical",basic.compare.cache_info().currsize,"rank",ranks.cache_info().currsize)
    print("cases",len(totals),"tests",sum(t[0] for t in totals.values()),
          "grouped",sum(t[1] for t in totals.values()))
    for mode in ("fast","signed"):
        h,*rows=(check.here/(mode+".txt")).read_text().splitlines()
        assert h=="case tests grouped base credit margin"
        assert [x.split()[0] for x in rows]==list(check.tags)
        margins={}
        for row in rows:
            tag,n,g,b,v,t=row.split()
            assert totals[tag]==(int(n),int(g),int(v))
            assert int(b)+int(v)==int(t)>0
            margins[tag]=int(t)
        print(mode,"minimum",min((v,k) for k,v in margins.items()))
    print("PASS")

if __name__=="__main__":
    run()
