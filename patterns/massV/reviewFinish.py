"""Independent enumeration, active lengths and marked-band reconstruction."""
from itertools import combinations
from functools import cache
from fractions import Fraction as Q
from math import gcd
from pathlib import Path
import gzip
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from even210.audit import direct

core=check.core
sites=set()


@cache
def physical(tag,z,e,side):
    s,h,p=map(int,tag)
    residues={10:0,22:0,28:0,30:0,40:2*s,42:4,60:6*h,66:4,70:0,100:2*p,150:4*side}
    active={m for m,x in residues.items() if not (2*e-x)%gcd(m,16) and not (z-x)%gcd(m,3)}
    assert 70 in active and (150 in active)==(side==z)
    values=[gcd(m,385**2) for m in active-{70}]
    return sum(1000//x for x in values if x%5==0),values.count(7),values.count(11)


def band(row,a):
    n=2**(4-a)
    return sum(row[n//2:n],Q())/(n-n//2)


@cache
def factors(side,z,l,u,caps,code):
    if z>=3:return ((Q(),)*4,)*2,{},{}
    tag="".join(map(str,code[7:]))
    row=[]
    for e in range(u,8,2**(l-1)):
        pos=physical(tag,z,e,side)
        sites.add((side,z,*pos))
        row.append(direct(caps,pos))
    H=tuple(band(sorted(x[0] for x in row),a) for a in range(1,5))
    assert all(0<=h<=1-Q(200,1000-caps[0]) for h in H)
    W={}
    for bits in row[0][1]:
        seq=sorted((x[1][bits] for x in row),reverse=True)
        for a in range(l,5):
            W[bits,a,False]=W[bits,a,True]=band(seq,a)
    S={}
    seq=sorted((x[2] for x in row),reverse=True)
    for a in range(1,5):
        n=2**(4-max(a,l))
        S[a,False]=S[a,True]=sum(seq[:n],Q())/n
    return (H,H),W,S


def cases(mode):
    with gzip.open(check.here/(mode+".gz"),"rt") as f:
        labels=list(map(int,next(f).split()[4:]))
        money={m:labels.index(m) for m in check.special}
        out=[]
        for line in f:
            cut,tag,count,base,*g=line.split()
            gain={m:int(g[i]) for m,i in money.items()}
            if int(base)+sum(sorted(gain.values())[:9])<=0:
                for group in combinations(sorted(gain),9):
                    if int(base)+sum(gain[m] for m in group)<=0:out.append((cut,tag,group))
        return out


def run(bounds):
    rows=cases("signed")
    assert rows==cases("fast") and len(rows)==13
    saved=check.t.overrides()
    expected={}
    for line in (check.here/"finish-signed.txt").read_text().splitlines()[1:-2]:
        cut,tag,z,count,margin,*rest=line.split()
        expected[cut,tag,int(z),tuple(map(int,rest))]=(int(count),int(margin))
    for side in range(2):
        def allowed(m,r,code,u,c):
            if m==150:return r==4*side
            return check.t.allowed(m,r,code,u,c)
        core.allowed=allowed
        core.factors=lambda *p:factors(side,*p)
        for cut,tag,omit in rows:
            weights=check.t.certs(cut,saved)[tag]
            code=check.t.prev.code_for(tag)
            jobs={}
            for key,w in weights:
                if key[0]!="p":continue
                req=check.request(key,code,cut)
                shape,caps,order,bands=req
                shifted=tuple(m for m in order if m not in omit)+tuple(reversed(omit))
                prices=core.task((shape,caps,shifted,bands))
                for m in omit:prices[m]=0
                jobs[req]=prices
            n,margin=core.check(code,cut,None,weights,bounds,jobs)
            print(cut,tag,side,*omit[:2],n,margin,flush=True)
            assert margin>0 and (n,margin)==expected.pop((cut,tag,side,omit))
    assert not expected
    print("physical profiles",len(sites),"maximum length",max(v[2] for v in sites))
    print("PASS")


if __name__=="__main__":
    assert sys.argv[3:]==["--signed"]
    n,u=map(Path,sys.argv[1:3])
    core.tables(n)
    run(core.revised(n,u))
