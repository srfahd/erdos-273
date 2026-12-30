"""Audit projected residues, physical credits and mixed support calculations."""
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import gcd
from pathlib import Path
import sys

if __package__:
    from . import check
else:
    import check
from joint378.audit import compare as ranks
from together.prefix import direct,split
from anchor02.audit import compare

if not __debug__:
    raise RuntimeError("Enable assertions")


def project(tag):
    code=check.code_for(tag)
    assert code[7:]==(1,1,1,"L"+tag,tuple(range(4)),tuple(range(4)))
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),70:(2,0),
            88:(8,2*int(tag[-1])),100:(4,2),250:(2,0),280:(2,0),420:(2,0)}
    zones={30:{0},42:{4},60:{0},66:{4},126:{4},150:{0},210:{4}}
    binary.update({112:(2,0),240:(2,0)})
    for m in (198,270,330,378,396):zones[m]={4}
    labels=set(check.core.mixed)|set(check.core.domain(check.cut)[0][1])
    assert (set(binary)|set(zones))<=labels
    count=0
    for m in labels:
        d,r=binary.get(m,(1,0))
        choices=zones.get(m,range(6))
        g=gcd(m,144)
        expected={i%g for i in range(r,144,d) if i%6 in choices}
        assert expected=={i for i in range(g) if check.allowed(m,i,code,None,check.cut)}
        count+=g
    return count



@cache
def physical(tag,z,t,j,k):
    points={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),
            60:(2,0),66:(0,1),70:(0,0),88:(2*int(tag),0),126:(0,1),
            150:(0,0),210:(0,1),250:(0,0),270:(0,1+3*(k//9)),
            330:(0,1),378:(0,1+3*(k%9))}
    if t%4==3:points[100]=2,0
    live=[gcd(m,385**3) for m,(x,y) in points.items()
          if (2*t-x)%gcd(m,32)==(z+3*j-y)%gcd(m,27)==0]
    a=sum(1000//x for x in live if x in (5,25,125))
    return a,live.count(7),live.count(11),live.count(35),live.count(55)

@cache
def wrapper(mark):
    return lambda z,caps,a,b,c,n:check.cell(z,caps,a,b,c,n,mark)

def run():
    assert sys.argv[3:]==["--signed"]
    assert set(check.tags)=={str(0 if q==2 else q) for q in range(4)}
    ks=tuple(range(81))
    check.core.tables(Path(sys.argv[1]))
    check.install()
    view=type("Profile",(),dict(code_for=check.code_for,cell=check.cell,b=check.prev.b))
    weights=check.base.certificates(check.here,check.tags)
    residues=0
    totals,splits,samples={},set(),{}
    for tag in check.tags:
        residues+=project(tag)
        code=check.code_for(tag)
        n=grouped=weight=0
        credit=Q()
        for key,w in weights[tag]:
            if key[0]!="p":continue
            n+=1
            _,z,l,u,d,e,f,order=key
            req=check.cross.request(key,code,check.cut)
            mode,z0,drop,row=req
            absent,depths,job=row
            assert mode=="L" and z0==z
            grid=range(u,16,2**(l-1))
            assert (100 in drop)==(z<2 and not any(t%4==3 for t in grid))
            assert set(drop)<={100}
            assert set(absent)=={m for i,m in enumerate((150,210)) if z!=i}
            assert depths==((1,) if z<2 and l==1 else (2,))
            gone=absent+drop
            assert job[2]==tuple(m for m in order if m not in gone)+drop+absent
            if z==1 and 7*(1000-e)>=2000:
                grouped+=1
                splits.add((row,2**(4-l)))
                samples.setdefault(l,row)
            caps=d,e,f
            weight+=w
            credit+=w*ranks(view,physical,ks,z,l,u,caps,tag)
            if z<2:
                for t,j,k in product(grid,range(9),ks if z else (9,)):
                    args=physical(tag,z,t,j,k)
                    assert check.position(z,t,j,k,code[7:])==args
                    compare(wrapper(args[-1]),z,caps,*args)
        totals[tag]=n,grouped,credit*10**15//weight
    print("residues",residues,"physical",compare.cache_info().currsize,"rank",ranks.cache_info().currsize)
    check.core.mixed[100]=(3,0,2,0,0)
    for req,size in splits:
        assert split(req,size)=={0:517}
    for req in samples.values():
        assert direct(req)=={0:517}
    print("distinct grouped",len(splits),"split prices",517*len(splits),"direct depths",sorted(samples))
    print("tests",sum(v[0] for v in totals.values()),"grouped",sum(v[1] for v in totals.values()))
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
        print(mode,"minimum",min((v,t) for t,v in margins.items()))
    print("PASS")


if __name__=="__main__":
    run()
