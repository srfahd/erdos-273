"""Direct lifts, loss bounds, and union strips in the 34 other geometries."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from math import gcd

if __package__:
    from . import check
else:
    import check
from even210.audit import diagram,partition
from unionR0 import audit as first

if not __debug__:
    raise RuntimeError("Enable assertions")


def directions(cut,tag,code):
    s,h,p=map(int,tag)
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2*s),60:(4,2*h),70:(2,0),
            88:(2,0),100:(4,2*p)}
    zones={30:{0},42:{4},60:{0},66:{4},126:{4},150:{0},210:{0}}
    if cut=="LSX":
        zones.update({108:{0,4},162:{3,5}})
    if cut.endswith("S"):
        zones[486]={3,5}
    if cut.endswith(("B","O")):
        zones[96 if cut[-1]=="B" else 192]={0,4,int(cut[0])}
    if cut.endswith("D"):binary[256]=(2,0)
    labels=set(check.core.mixed)|set(check.core.domain(cut)[0][1])
    assert (set(binary)|set(zones))<=labels
    total=0
    for m in labels:
        d,r=binary.get(m,(1,0))
        choices=zones.get(m,range(6))
        g=gcd(m,144)
        expected={i%g for i in range(r,144,d) if i%6 in choices}
        assert expected=={i for i in range(g) if check.core.allowed(m,i,code,None,cut)}
        total+=g
    return total


def mean(v):
    return sum(v,Q())/len(v)


@cache
def literal(z,l,u,caps,tag,removed):
    rows=[[first.direct(z,caps,first.counts(z,t,j,tag))
           for t in range(u,16,2**(l-1))] for j in range(9)]
    assert all([x[0] for x in row]==[x[0] for x in rows[0]] for row in rows)
    def lift(v):
        return sorted(list(v)*9)
    H={}
    W={}
    P={}
    for a in range(l,5):
        n=2**(5-a)
        band=slice(n//2,n) if a<4 else slice(0,1)
        seq=lift(mean(sorted(x[0] for x in row)[band]) for row in rows)
        H[a]=seq[0],mean(seq[27:81-removed])
        for bits in first.octets.bits:
            seq=lift(mean(sorted((x[1][bits] for x in row),reverse=True)[band])
                     for row in rows)
            W[bits,a,False]=seq[-1]
            W[bits,a,True]=mean(seq[removed:54])
    for a in range(1,5):
        n=1 if a==4 else 2**(5-max(a,l))
        seq=lift(mean(sorted((x[2] for x in row),reverse=True)[:n]) for row in rows)
        P[a,False],P[a,True]=seq[-1],mean(seq[removed:])
    return H,W,P


@cache
def compare(z,l,u,caps,code):
    H,W,P,C=check.base.envelope(z,l,u,caps,code)
    assert not C
    if z>=3:
        assert not W and not P and not any(H[0]+H[1])
        return
    h,w,p=literal(z,l,u,caps,code[-1],code[5+z])
    assert all(h[a]==(H[0][a-1],H[1][a-1]) for a in range(l,5))
    assert w==W and p==P
    if l==4:
        assert all(r[2]==r[3] for r in H)


def run():
    partition()
    check.install()
    assert check.core is first.check.core
    assert {p.stem for p in check.here.glob("*.gz")}<=set(check.cuts)
    records=Counter()
    expected=[]
    fees=masks=unions=reused=0
    for cut in check.cuts:
        fees+=diagram(cut)
        data=check.source(cut)
        reused+=len(check.tags)-len(data)
        for tag in check.tags:
            code=check.g.code_for(cut,tag)
            assert all(81-code[5+z]==len(check.core.domain(cut)[z][0][0]) for z in (0,1))
            masks+=directions(cut,tag,code)
            cert=check.certificate(data,tag)
            records.update(k[0] for k,v in cert)
            keys=[key for key,w in cert if key[0]=="p"]
            for key in keys:
                _,z,l,u,d,e,f,order=key
                compare(z,l,u,(d,e,f),code)
                if z==0:
                    first.strips(key,code,cut)
                    unions+=1
            expected.append((cut,tag,len(keys)))
    print("fees",fees,"residues",masks,"profiles",literal.cache_info().currsize)
    print("comparisons",len(expected),"reused",reused,"union tests",unions)
    print("records",sorted(records.items()))
    for mode in ("fast","signed"):
        path=check.here/(mode+".txt")
        header,*rows=path.read_text().splitlines()
        assert header=="geometry case tests margin"
        data=[r.split() for r in rows]
        assert expected==[(c,t,int(n)) for c,t,n,r in data]
        assert all(int(r)>0 for c,t,n,r in data)
        print(mode,"minimum",*min((int(r),c,t) for c,t,n,r in data))
    print("PASS")


if __name__=="__main__":
    run()
