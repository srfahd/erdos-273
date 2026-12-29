"""Reconstruct the physical widths of expansion at 5 and the cases at 180."""

from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import gcd
from pathlib import Path
import sys
import gzip
import json

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from expand333T import check as general
from q0180 import check as refined
from common555D.audit import verify, eligible

if not __debug__:
    raise RuntimeError("Enable assertions")


@cache
def direct(z,q,j,caps,params):
    s,h,p,branch,side,y = params[:6]
    final,at180 = len(params)>=8,len(params)==9
    wide = params[-1]
    coordinates = {10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2*s,0),42:(0,1),
                   60:(2*h,1),66:(0,1),70:(0,0),100:(2*p,0),150:(0,0),210:(0,1)}
    if branch>=2:
        coordinates[250]=(0,0)
    if branch>=3:
        coordinates[126]=(0,1)
    if not final and branch>=4:
        coordinates[198]=(0,1+3*(branch-4))
    if side in ("R","L"):
        coordinates[270]=(0,int(side=="L")+3*y)
    if final:
        tag = params[6]
        if tag.startswith("Q"):
            coordinates[112]=(0,0)
            coordinates[88]=(2*int(tag[-1]),0)
        else:
            assert tag=="S"
    if at180 and params[7]!="99":
        half,third=map(int,params[7])
        coordinates[180]=(2*half,3*third)
    active = {m for m,(x,t) in coordinates.items()
              if (2*q-x)%gcd(m,16)==0 and (z+3*j-t)%gcd(m,27)==0}
    targets = active & {70,210}
    assert targets==({70} if z==0 else {70,210})
    single = active-targets
    a,b,c = [sum((Q(1,gcd(m,t**3)) for m in single if m%t==0),Q()) for t in (5,7,11)]
    d,e,f = [Q(t,1000) for t in caps]
    v = Q(1,5)/(1-d)
    U = max(v,min(1,(1-a)/(1-d)))
    V = min(1,(1-b)/(1-e))
    W = min(1,(1-c)/(1-f))
    assert b+Q(len(targets),7)<=Q(6,7)
    inside = min(1,(1-b-Q(len(targets),7))/(1-e))
    available = min(U,(4-len(active & {10,30}))*v)
    if wide and Q(len(targets),7)/(1-e)<=1:
        excess = max(Q(),(1-a)/(1-d)-1)
        w = max(v/5,v-excess)
        available = max(v,min(available,U-w))
    joint = U*V-(available*V+(U-available)*inside)
    assert general.n.physical(z,q,j,caps,params)==(1-U,1-V,1-W,joint,Q())
    return U,V,W,joint


def run():
    assert general.n is refined.n
    for module in (general,refined):
        expected_rows = []
        count,tests,groups,cells=0,0,0,0
        for case in module.cases:
            if module==general:
                module.install(case)
                bases = list(module.variants(case))
            else:
                module.install()
                bases = [(1,0,1,1,0,0,0,1,1,1,4,"R",0,"Q0",case)]
            cert = json.load(gzip.open(module.here/(case+".gz")))
            for base in bases:
                count += 1
                ntests = sum(k[0]=="p" for k,v in cert)
                cols = [case,str(base[10]),str(base[12])] if module==general else [case]
                expected_rows.append([*cols,str(ntests)])
                for wide in (False,True):
                    code = (*base,wide)
                    if module==refined:
                        expected = set()
                        for t in range(144):
                            if case=="99":
                                yes = t%6!=0
                            else:
                                yes = t%6==0 and (t//2)%2==int(case[0])
                            if yes:
                                expected.add(t%36)
                        assert expected=={i for i in range(36) if module.allowed(180,i,code,None,"333T")}
                    for k,v in cert:
                        if k[0]!="p":continue
                        tests += 1
                        _,z,l,r,d,e,f,order=k
                        groups += eligible(k,code)
                        cells += verify(z,l,r,(d,e,f),code,direct)
        for mode in ("fast","signed"):
            body = (module.here/(mode+".txt")).read_text().splitlines()[1:]
            rows = [s.split() for s in body]
            assert [r[:-2] for r in rows]==expected_rows
            for row in rows:
                a,b = map(int,row[-2:])
                assert a<0 and a<=b
                assert (b>0)==(row[0] in ("a110","a111C","bS","aL"))
        print(module.__name__,"cases",count,"tests",tests,"grouped",groups,"entries",cells,flush=True)
    assert set(refined.cases)=={"99","00","10","01","11"}
    for x,j in product(range(36),range(9)):
        if x%6:continue
        row = (x//3)%3
        perm = [(y-j)%9 for y in range(9)]
        assert perm[j]==0
        if perm[row]%3==2:
            perm = [(-y)%9 for y in perm]
        assert perm[j]==0 and perm[row]%3 in (0,1)
        assert sorted(perm)==list(range(9))
        assert all(perm[y]%3==perm[y%3]%3 for y in range(9))
    print("PASS")


if __name__=="__main__":
    run()
