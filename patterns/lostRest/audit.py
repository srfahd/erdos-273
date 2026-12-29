"""Enumerate addresses and reconstruct the estimates on a list of 81 rows."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import gcd,lcm
import gzip
import json

import check
from common555D.audit import split as orientations
from finish555D.audit import split as refinements
from loss0100.confirm import key
from routes389.audit import T,zone

if not __debug__:
    raise RuntimeError("Enable assertions")


def partition():
    sites = (0,1,3,5)
    counts = Counter()
    for a,b,c,u,v,p in product(sites,sites,sites,sites,sites,(0,3)):
        cut=key(a,b,c,u,v,p)
        expected=None
        if b in (0,1):
            expected=str(b)+(str(c) if c<2 else "S")
        elif a==b and c==0:
            expected=f"{a}{b}0"
        elif a==b and c==1 and u==v==8-a:
            expected=f"{a}{b}1"+("T" if p else "D")
        if expected is not None:
            assert cut==expected and cut in check.cuts
            counts[cut]+=1
            d=tuple(3*(z==b)+(z==c) for z in range(2))
            assert 1<=sum(d)<=4 and check.code_for(cut,"000")[5:7]==d
        else:
            assert cut not in check.cuts
    assert set(counts)==set(check.cuts) and sum(counts.values())==1092
    print("geometries",sorted(counts.items()))
    first=orientations()
    last=refinements()
    tags={tag+(str(y) if tag=="L" else "") for tag,d,y in first if tag!="R"}
    tags.update("b"+t for t in last)
    assert sum(n for (t,d,y),n in first.items() if t=="R")*16==sum(last.values())
    assert tags==set(check.tags) and len(tags)==21


def supports(cut,code):
    s,h,p,branch,mode,y,tag = code[7:]
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2*s),60:(4,2*h),
            70:(2,0),88:(2,0),100:(4,2*p)}
    zones={30:{0},150:{0},42:{4},60:{4},66:{4},210:{4}}
    if branch:
        binary[250]=(2,int(branch==1))
    if branch>=2:
        zones[126]={4} if branch>=3 else set(range(6))-{4}
    if branch>=3:
        zones[198]={4} if branch>=4 else set(range(6))-{4}
    if mode in ("S","L","R"):
        zones[270]={"S":{1,3,5},"L":{4},"R":{0}}[mode]
    if tag=="S":
        binary[112]=(2,1)
    if tag.startswith("H"):
        binary[112]=(16,2*int(tag[1]))
    if tag.startswith("Q"):
        binary[112]=(16,0)
        binary[88]=(8,2*int(tag[1]))
    if cut.endswith("D"):
        binary[256]=(2,0)
    if cut.endswith("S"):
        zones[486]={3,5}
    labels=set(check.core.mixed)|set(check.core.domain(cut)[0][1])
    count=0
    for m in labels:
        d,r=binary.get(m,(1,0))
        choices=zones.get(m,range(6))
        g=gcd(m,144)
        expected={i%g for i in range(r,144,d) if i%6 in choices}
        assert expected=={i for i in range(g) if check.allowed(m,i,code,None,cut)}
        count+=g
    return count


def shapes(cut):
    long=cut[0] in "35"
    deleted={108,162,486} if long else {162}
    if not long and not cut.endswith("S"):
        deleted.add(486)
    if cut[-1] in "DT":
        deleted.update((96,192))
    if cut.endswith("T"):
        deleted.add(256)
    losses=check.code_for(cut,"000")[5:7]
    for z in (0,1,3,5):
        a=int(cut[0])
        if z in (0,1):
            shape=((128,)*(81-losses[z]),5)
        else:
            loss=12*(cut[-1] in "DT" and z==8-a)+int(cut.endswith("T"))
            big=(27 if z==3 else 54)-12*(z==a)
            shape=((48-loss,)*big+(16-loss,)*(27 if z==3 else 0),5)
        for level in range(1,5 if z<2 else 2):
            for u in range(2**(level-1)):
                actual,fees=check.geometry(z,level,u,cut)
                assert actual==(tuple(w//2**(level-1) for w in shape[0]),5)
                if level==4:
                    assert all(i>=4 for i,j in check.core.histogram(actual,check.core.A,check.core.J))
                assert {96,108,162,192,256,486}-set(fees)==deleted
                for m,fee in fees.items():
                    if not long and z>=3:
                        # Both untouched small regions retain their physical
                        # pattern on the grid modulo 144.
                        n=max(Counter(x%gcd(m,144) for x in T if zone(x)==z).values())
                        d=lcm(m,144)
                    else:
                        n=sum(min(w,256//gcd(m,256)) for w in actual[0][:243//gcd(m,243)])
                        d=lcm(m,256*243)
                    assert fee==(n*10**16+d-1)//d


@cache
def direct(z,t,j,params):
    s,h,p,branch,mode,y,tag=params
    points={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2*s,0),42:(0,1),
            60:(2*h,1),66:(0,1),70:(0,0),100:(2*p,0),150:(0,0),210:(0,1)}
    if branch>=2:
        points[250]=(0,0)
    if branch>=3:
        points[126]=(0,1)
    if mode in ("R","L"):
        points[270]=(0,int(mode=="L")+3*y)
    if tag.startswith("H"):
        points[112]=(2*int(tag[1]),0)
    if tag.startswith("Q"):
        points[112]=(0,0)
        points[88]=(2*int(tag[1]),0)
    active={m for m,(x,r) in points.items()
            if (2*t-x)%gcd(m,32)==0 and (z+3*j-r)%gcd(m,27)==0}
    assert (active & {70,210})==({70} if z==0 else {70,210})
    single=active-{70,210}
    a,b,c=[sum((Q(1,gcd(m,v**3)) for m in single if m%v==0),Q()) for v in (5,7,11)]
    actual=check.positions(z,t,j,0,params)
    assert actual==(1000*a,7*b,11*c,0,0)
    return actual


def lists(physical,z,l,caps,d,H,W,P,C):
    # Rebuild the 81 rows literally. The extremal deletion is allowed
    # to vary separately for each upper or lower bound.
    rows=[[check.prev.prev.cell(z,caps,*p) for p in row] for row in physical]
    def lift(v):
        return sorted(list(v)*9)
    def mean(v):
        return sum(v,Q())/len(v)
    for a in range(l,5):
        size=2**(5-a)
        band=slice(size//2,size) if a<4 else slice(0,1)
        seq=lift(mean(sorted(x[0] for x in row)[band]) for row in rows)
        assert H[0][a-1]==seq[0]
        assert H[1][a-1]==mean(seq[27:81-d])
        for i,bits in enumerate(check.prev.prev.bits3):
            seq=lift(mean(sorted((x[1][i] for x in row),reverse=True)[band]) for row in rows)
            assert W[bits,a,False]==seq[-1]
            assert W[bits,a,True]==mean(seq[d:54])
    for a in range(1,5):
        n=1 if a==4 else 2**(5-max(a,l))
        seq=lift(mean(sorted((x[2] for x in row),reverse=True)[:n]) for row in rows)
        assert P[a,False]==seq[-1] and P[a,True]==mean(seq[d:])
    seq=lift(sum(x[3] for x in row) for row in rows)
    assert C==sum(seq[:81-d])/7776


def run():
    partition()
    expected={}
    records=Counter()
    files=set()
    seen=set()
    count=0
    for cut in check.cuts:
        shapes(cut)
        for tag in check.tags:
            code=check.code_for(cut,tag)
            count+=supports(cut,code)
            path=check.source(cut,tag)
            cert=json.load(gzip.open(path))
            if path not in files:
                records.update(k[0] for k,v in cert)
                files.add(path)
            tests=groups=0
            for key,weight in cert:
                if key[0]!="p":
                    continue
                tests+=1
                _,z,l,u,d,e,f,order=key
                groups+=int(z==1 and 2000<=7*(1000-e))
                if z>=3:
                    assert l==1
                    continue
                cell=z,l,u,(d,e,f),code
                if cell not in seen:
                    seen.add(cell)
                    rows=[[direct(z,t,j,code[7:]) for t in range(u,16,2**(l-1))]
                          for j in range(9)]
                    lists(rows,z,l,(d,e,f),code[5+z],*check.envelope(*cell))
            expected[cut,tag]=tests,groups
    print("residues",count,"physical",direct.cache_info().currsize,"profiles",len(seen))
    print("files",len(files),"records",sorted(records.items()))
    print("comparisons",len(expected),"tests",sum(v[0] for v in expected.values()),
          "grouped",sum(v[1] for v in expected.values()))
    for mode in ("fast","signed"):
        path=check.here/(mode+".txt")
        header,*data=path.read_text().splitlines()
        assert header=="cut case tests grouped base credit margin"
        rows=[s.split() for s in data]
        assert list(expected)==[(c,t) for c,t,*_ in rows]
        for c,t,n,g,b,e,r in rows:
            assert expected[c,t]==(int(n),int(g))
            assert int(b)+int(e)==int(r)>0
        for cut in check.cuts:
            print(mode,cut,*min((int(r[-1]),r[1]) for r in rows if r[0]==cut))
        print(mode,"minimum",*min((int(r[-1]),r[0],r[1]) for r in rows))
    print("PASS")


if __name__=="__main__":
    run()
