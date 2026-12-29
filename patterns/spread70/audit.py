"""Independent residue, shortening and rank checks for a single quarter inside the half of 28."""

from collections import Counter,defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import gcd,lcm,prod
import gzip
import json

if __package__:
    from . import check
else:
    import check
from loss0100.confirm import key

if not __debug__:
    raise RuntimeError("Enable assertions")


def shorten():
    count=0
    for a,b in product(range(1,70,2),range(1,28,2)):
        quarters=[x for x in range(a,280,70) if (x-b)%4==0]
        assert len(quarters)==2
        for x in quarters:
            assert {y for y in range(a,280,70) if (y-x)%8==0}=={x}
            for l in range(1,5):
                for u in range(2**(l-1)):
                    if l>=2 and u%2==1:
                        assert (x-b-2*u)%2**l!=0
                    elif l>=3 and (x-b-2*u)%8==0:
                        assert any((y-b-2*u)%2**l==0 for y in range(x,560,280))
            count+=1
    print("quarter lifts",count)


def partition():
    sites=(0,1,3,5)
    groups=defaultdict(list)
    for x in product(sites,sites,sites,sites,sites,(0,3)):
        cut=key(*x)
        if cut is None:
            cut=str(x[0])*3+("D" if x[-1]==0 else "T")
        groups[cut].append(x)
        assert tuple(3*(x[1]==z)+(x[2]==z and 486 not in check.core.domain(cut)[z][1]) for z in range(2))==check.code_for(cut,"000")[5:7]
    assert set(groups)==set(check.all_cuts) and sum(map(len,groups.values()))==2048
    return groups


def supports(cut,code,group):
    s,h,p=map(int,code[-1])
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2*s),60:(4,2*h),
            70:(2,0),88:(2,0),100:(4,2*p)}
    zones={30:{0},42:{4},60:{0},66:{4},150:{0,4},210:{0,4}}
    labels=set(check.core.mixed)|set(check.core.domain(cut)[0][1])
    total=0
    for m in labels:
        g=gcd(m,144)
        d,a=binary.get(m,(1,0))
        choices=zones.get(m,range(6))
        expected={i%g for i in range(a,144,d) if i%6 in choices}
        for j,t in enumerate((108,162,486,96,192,256)):
            if m==t:
                allowed={x[j] for x in group}
                if len(allowed)<(2 if m==256 else 4):
                    expected={i for i in range(g)
                              if 3*(i%2)+(i%3 if m!=256 else 0) in allowed}
        assert expected=={i for i in range(g) if check.allowed(m,i,code,None,cut)},(cut,m)
        total+=g
    return total


@cache
def direct(z,t,j,tag):
    s,h,p=map(int,tag)
    point={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2*s,0),42:(0,1),
           60:(2*h,0),66:(0,1),100:(2*p,0)}
    active={m for m,(x,r) in point.items()
            if (2*t-x)%gcd(m,32)==0 and (z+3*j-r)%gcd(m,27)==0}
    singles=active
    a,b,c=[sum((Q(1,gcd(m,v**3)) for m in singles if m%v==0),Q()) for v in (5,7,11)]
    actual=check.position(z,t,j,0,(tag,))
    assert actual==(1000*a,7*b,11*c,0)
    return actual


@cache
def widths(z,caps,entry):
    a,b,c,g=entry
    d,e,f=(Q(x,1000) for x in caps)
    v,r,s=(1/(n*(1-x)) for n,x in zip((5,7,11),(d,e,f)))
    U=min(Q(1),5*v*(1-Q(min(800,a),1000)))
    V=min(Q(1),(7-b)*r)
    W=min(Q(1),(11-c)*s)
    Y=min(Q(1),(7-b-g)*r)
    w=max(v/5,v-max(Q(),d-Q(a,1000))/(1-d))
    assert 0<=w<=v<=U
    gain=w*(V-Y)
    alpha=1-v,1-r,1-s
    vec=[]
    for bits in check.six.bits3:
        base=prod(1 if i or not k else (x-y)/k
                  for i,x,y,k in zip(bits,(U,V,W),(v,r,s),alpha))
        if not any(bits[:2]) and all(alpha):
            off=1 if bits[2] else (W-s)/(1-s)
            base=max(Q(),base-off*gain/((1-v)*(1-r)))
        vec.append(base)
    pure=((U-w)*V+w*Y)*W
    bonus=(1-W)*((U-w)*(1-V)+w*(1-Y))+max(Q(),Q(a-1000,1000)/(1-d))
    result=1-U,tuple(vec),pure,bonus
    assert result==check.cell(z,caps,*entry)
    return result

def lists(physical,z,l,caps,d,H,W,P,C):
    # Rebuild the 81 rows literally. The extremal deletion is allowed
    # to vary separately for each upper or lower bound.
    rows=[[widths(z,caps,p) for p in row] for row in physical]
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
        for i,bits in enumerate(check.six.bits3):
            seq=lift(mean(sorted((x[1][i] for x in row),reverse=True)[band]) for row in rows)
            assert W[bits,a,False]==seq[-1]
            assert W[bits,a,True]==mean(seq[d:54])
    for a in range(1,5):
        n=1 if a==4 else 2**(5-max(a,l))
        seq=lift(mean(sorted((x[2] for x in row),reverse=True)[:n]) for row in rows)
        assert P[a,False]==seq[-1] and P[a,True]==mean(seq[d:])
    seq=lift(sum(x[3] for x in row) for row in rows)
    assert C==sum(seq[:81-d])/7776


def run(cuts,source,directory):
    shorten()
    groups=partition()
    check.install()
    assert check.core.mixed[70]==(3,0,1,1,0)
    files=set()
    expected={}
    profiles=set()
    count=0
    for cut in cuts:
        for tag in check.tags:
            code=check.code_for(cut,tag)
            count+=supports(cut,code,groups[cut])
            path=source(cut,tag)
            files.add(path)
            cert=json.load(gzip.open(path))
            tests=omits=0
            for key,weight in cert:
                if key[0]!="p":continue
                _,z,l,u,d,e,f,order=key
                tests+=1
                omit,job=check.request(key,code,cut)
                if z>=3:
                    assert not omit and l==1
                    continue
                q=range(u,16,2**(l-1))
                assert omit==all(x%2==1 for x in q)
                omits+=int(omit)
                caps=d,e,f
                profile=z,l,u,caps,tag,code[5+z]
                if profile not in profiles:
                    profiles.add(profile)
                    physical=[[direct(z,t,j,tag) for t in q] for j in range(9)]
                    lists(physical,z,l,caps,code[5+z],*check.b.envelope(z,l,u,caps,code))
            expected[cut,tag]=tests,omits
    assert {p for p in files if p.parent==directory}==set(directory.glob("*.gz"))
    print("placements",sum(len(groups[c]) for c in cuts),"geometries",len(cuts))
    print("projections",count,"profiles",len(profiles),"files",len(files))
    print("comparisons",len(expected),"tests",sum(n for n,v in expected.values()),
          "omissions",sum(v for n,v in expected.values()))
    for mode in ("fast","signed"):
        values={}
        path=directory/(mode+".txt")
        for line in path.read_text().splitlines()[1:]:
            cut,tag,n,v,b,c,m=line.split()
            assert (cut,tag) not in values
            assert expected[cut,tag]==(int(n),int(v))
            assert int(b)+int(c)==int(m)>0
            values[cut,tag]=int(m)
        assert values.keys()==expected.keys()
        print(mode,"minimum",*min((v,c,t) for (c,t),v in values.items()))
    print("PASS")


if __name__=="__main__":
    run(check.cuts,check.source,check.here)
