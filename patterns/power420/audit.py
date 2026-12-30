"""Independent rank coefficients for the shortened traces of 150 and 210."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from math import gcd
from itertools import product
import gzip
import json

if __package__:
    from . import check
else:
    import check
from even210.audit import diagram,partition

if not __debug__:
    raise RuntimeError("Enable assertions")


def supports(cut,tag):
    code=check.code_for(tag)
    s,h,p=map(int,tag[:3])
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2*s),60:(4,2*h),70:(2,0),
            88:(2,0),100:(4,2*p)}
    zones={30:{0},42:{4},60:{0},66:{4},210:{4},150:{0}}
    zones.update({m:{4} for m in (126,198,330,378,396)})
    zones[270]={0}
    zones.update({240:{0,4},336:{4},462:{4},420:{0}})
    binary[250]=binary[280]=(2,0)
    half,slot,x,y,w,j0=map(int,tag[-6:])
    binary[420]=(4,2*half)
    if slot<9:binary[88]=(8,2*slot)
    binary[112]=(2,0) if x==9 else (16,2*x)
    if y<9:binary[336]=(16,2*y)
    if w<9:binary[396]=(4,2*w)
    labels=set(check.core.mixed)|set(check.core.domain(cut)[0][1])
    assert (set(binary)|set(zones))<=labels
    total=0
    for m in labels:
        d,r=binary.get(m,(1,0))
        choices=zones.get(m,range(6))
        g=gcd(m,144)
        expected={i%g for i in range(r,144,d) if i%6 in choices}
        assert expected=={i for i in range(g) if check.allowed(m,i,code,None,cut)}
        total+=g
    return total


@cache
def physical(tag,z,q,j):
    s,h,p=map(int,tag[:3])
    _,x,y,_=tag.split("-")
    points={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2*s,0),42:(0,1),
            60:(2*h,0),66:(0,1),70:(0,0),100:(2*p,0),126:(0,1),250:(0,0),270:(0,0)}
    if str(q%4) in x:points[150]=(0,0)
    if str(q%4) in y:points[210]=(0,1)
    half,slot,x,y,w,j0=map(int,tag[-6:])
    points[420]=(2*half,0)
    if slot<9:points[88]=(2*slot,0)
    if x<9:points[112]=(2*x,0)
    if y<9:points[336]=(2*y,1)
    if j0<9:points[396]=(2*w,1+3*j0)
    active={m for m,(x,y) in points.items()
            if (2*q-x)%gcd(m,16)==0 and (z+3*j-y)%gcd(m,27)==0}
    assert 70 in active
    low=[gcd(m,385**3) for m in active-{70,210,420}]
    row=sum(1000//w for w in low if w%5==0),low.count(7),low.count(11)
    a,b,(c,t)=check.position(z,q,j,0,check.code_for(tag)[7:])
    assert row==(a,b,c) and t==len({210,420}&active)
    return row+(t,)


@cache
def direct(z,caps,entry):
    L,b,c,p=entry
    gamma = [Q(1000,1000-t) for t in caps]
    v,x,y = [a/t for a,t in zip(gamma,(5,7,11))]
    a = Q(L,1000)
    U = max(v,min(1,(1-a)*gamma[0]))
    B = [max(Q(),1-gamma[1]*(1-Q(b+i,7))) for i in range(3)]
    C,T = [max(Q(),1-gamma[2]*(1-Q(c+i,11))) for i in (0,z)]
    budget = max(Q(),(1-a)*gamma[0]-1)
    widths = []
    for _ in range(1+p):
        length = max(v/5,v-budget)
        budget -= v-length
        widths.append(length)
    saving = max(Q(),a-1)*gamma[0]
    if b+p<=5:
        saving += C*U*B[0]+B[0]*v*(T-C)
        for i,(l,r) in enumerate(zip([0]+widths,widths)):
            saving += (r-l)*C*(B[len(widths)-i]-B[0])
    def value(bits):
        i,j,h = bits or (0,0,0)
        vx,vy,vz = (v,x,y) if bits else (0,0,0)
        X,Y,Z = (1 if i else U-vx),(1 if j else 1-B[0]-vy),(1 if h else 1-C-vz)
        denom = (1 if i else 1-vx)*(1 if j else 1-vy)*(1 if h else 1-vz)
        if bits and not all((1-v,1-x,1-y)):
            out=Q(1)
            for bit,g,a in zip(bits,(v,x,y),(U,1-B[0],1-C)):
                if not bit and g<1:out*=(a-g)/(1-g)
            return out
        d = min(1-x-B[0],B[1]-B[0]) if not j and not i else 0
        e = min(1-x-B[0]-d,B[1]-B[0]) if not j and not i and p else 0
        f = T-C if not h and not i else 0
        yy = [(Y-d-e,0),(d,widths[0]),(e,widths[-1])]
        zz = [(Z-f,0),(f,v)]
        amount = sum(a1*a2*(X-max(s1,s2)) for a1,s1 in yy for a2,s2 in zz)
        return max(0,amount)/denom
    return 1-U,{bits:value(bits) for bits in product(range(2),repeat=3)},value(None),saving


@cache
def compare(z,l,u,caps,tag):
    code=check.code_for(tag)
    H,W,P,C=check.b.envelope(z,l,u,caps,code)
    xs=sum(direct(z,caps,physical(tag,z,q,j))[3]
           for q in range(u,8,2**(l-1)) for j in range(9)) if z<2 else 0
    assert C==Q(xs,432)
    if z>=3:
        assert not W and not P and not any(H[0]+H[1])
        return
    rows=[[direct(z,caps,physical(tag,z,q,j)) for q in range(u,8,2**(l-1))] for j in range(9)]
    def mean(v):
        return sum(v,Q())/len(v)
    def band(seq,a):
        n=2**(4-a)
        return mean(seq[n//2:n])
    for a in range(l,5):
        hs=sorted(band(sorted(r[0] for r in row),a) for row in rows)
        assert H[0][a-1]==hs[0] and H[1][a-1]==mean(hs[3:])
        for bits in rows[0][0][1]:
            high=sorted(band(sorted((r[1][bits] for r in row),reverse=True),a) for row in rows)
            assert W[bits,a,False]==max(high) and W[bits,a,True]==mean(high[:6])
    if l==4:assert H[0][2]==H[0][3]
    for a in range(1,5):
        pure=[mean(sorted((x[2] for x in row),reverse=True)[:2**(4-max(a,l))]) for row in rows]
        assert P[a,False]==max(pure) and P[a,True]==mean(pure)


def run():
    partition()
    cut=check.cut
    check.install()
    reps=Counter()
    for bits in ("101","111"):
        for half,slot,x,y,w,j0 in product(range(2),range(4),range(8),range(8),range(2),range(3)):
            if half:
                key="199999"
            elif slot!=3:
                key="0"+str(slot%2)+"9999"
            elif x%2 or bits=="111":
                key="03"+str(x%4 if x%2 else 0)+"999"
            else:
                if y%2==0:y=0 if x==y else 4 if x%4==y%4 else 2
                else:y%=4
                key="030"+str(y)+(str(w)+str(min(1,j0) if w else 9) if y in (2,4) else "99")
            reps[f"{bits}-012-012-{key}"]+=1
    assert set(check.tags)==set(reps)
    print("placements",sum(reps.values()),"representatives",len(reps))
    expected={}
    records=Counter()
    masks=0
    fees=diagram(cut)
    for tag in check.tags:
        masks+=supports(cut,tag)
        cert=json.load(gzip.open(check.here/(tag+".gz")))
        records.update(k[0] for k,v in cert)
        code=check.code_for(tag)
        keys=[key for key,w in cert if key[0]=="p"]
        averages=0
        for key in keys:
            _,z,l,u,a,b,c,order=key
            assert all(m in order for m in (150,210,420))
            absent,depths,job=check.prev.request(key,code,cut)
            hits=[]
            for t in range(u,8,2**(l-1)):
                hits.append(z<2 and str(t%4) in tag.split("-")[z+1])
            active=set((150,210))-set(absent)
            assert active==({(150,210)[z]} if any(hits) else set())
            assert job[2]==tuple(m for m in order if m not in absent)+absent
            if any(hits):
                assert set(depths)<={1,2,3}
                # Length in eighths of the odd parity, before normalization.
                assert sum(min(len(hits),2**(4-h)) for h in depths)==sum(hits)*len(depths)
                if len(depths)>1:
                    assert depths==(1,2) and l==1 and sum(hits)==6
                    assert next(iter(active))%5==0
            averages+=len(depths)>1
            compare(z,l,u,(a,b,c),tag)
        expected[tag]=len(keys),averages
    print("fees",fees,"residues",masks,"profiles",compare.cache_info().currsize)
    print("comparisons",len(expected),"records",sorted(records.items()))
    print("averages",sum(v[1] for v in expected.values()))
    for mode in ("fast","signed"):
        path=check.here/(mode+".txt")
        header,*rows=path.read_text().splitlines()
        assert header=="case tests averages base credit margin"
        data=[r.split() for r in rows]
        assert list(expected)==[r[0] for r in data]
        for tag,n,o,x,y,r in data:
            assert expected[tag]==(int(n),int(o))
            assert int(x)+int(y)==int(r)>0
        print(mode,"minimum",*min((int(r[-1]),r[0]) for r in data))
    print("PASS")


if __name__=="__main__":
    run()
