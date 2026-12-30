"""Reprice fixed comparison lists with the newly forced placements.

Each run reads both external inputs. Outputs are integer diagnostics.
"""
from fractions import Fraction as Q
from math import gcd
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
from position180V.product import addresses


def group(m,r):
    if m==420:
        assert r%6 in (0,4)
        return str(r%6//4)+str(r%4//2)
    if m in (112,280):
        return str(r%8//2)
    assert r%6 in (0,4)
    return str(r%6//4)


def compare(t,tag,cert,bounds):
    core=t.core
    code=t.code_for(tag)
    def rule(m,r,x,u,c):
        if t.__name__=="quarter2V.check" and m==240:
            return r%6==0
        return t.allowed(tag,m,r,code,u,c)
    core.allowed=rule
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    jobs={r:t.price(r) for r in {t.request(k,code,t.cut) for k,v in keys}}
    credit=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    gains={}
    def report(prices,weight,gap):
        unit=Q(10**15,core.S*weight)
        for m in (112,240,280,336,420,600):
            vals={}
            for r in range(gcd(m,144)):
                if rule(m,r,code,None,t.cut):
                    key=group(m,r)
                    vals[key]=max(vals.get(key,0),prices[m][r])
            high=max(vals.values())
            gains[m]={k:(high-n)*unit for k,n in vals.items()}
        gains[0]=(gap+credit)*10**15/weight
    count,base=core.check(code,t.cut,None,cert,bounds,jobs,report=report)
    assert count==len(keys)
    assert 0<=gains[0]-base-credit*10**15/sum(v for k,v in keys)<1
    t.prev.prev.price.cache_clear()
    t.base.price.cache_clear()
    return gains


def candidates(side):
    for a in addresses():
        if a[180]!="0" or a[270]!=side:continue
        if side=="0" and a[240]!="0":continue
        if side=="1" and a[420]!="00":continue
        yield a


def main():
    note,update=map(Path,sys.argv[1:3])
    side=sys.argv[4]
    assert sys.argv[3] in ("--fast","--signed") and side in ("0","1")
    if side=="1":
        from meet180V import check as t
    else:
        from quarter2V import check as t
    t.core.tables(note)
    t.install()
    B=t.core.revised(note,update)
    certs=t.certificates()
    print("case source tuples positive min max")
    for a in ("012","013"):
        for x in "02":
            if side=="1":
                tag=f"{a}-3-{x}E009"
                source="013-2-"+x+"E009"
            else:
                tag=f"{a}-3-D0{x}1C"
                source="013-2-D0"+x+"1C"
            data=compare(t,tag,certs[source],B)
            vals=[int((data[0]+sum(data[m][p[m]] for m in data if m))//1)
                  for p in candidates(side) if p[112]==x]
            assert len(vals)==(16 if side=="1" else 24)
            print(tag,source,len(vals),sum(n>0 for n in vals),min(vals),max(vals),flush=True)


if __name__=="__main__":
    main()
