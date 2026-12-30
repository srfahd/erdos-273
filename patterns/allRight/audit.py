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
    zones.update({126:{4},198:{4},330:{4},378:{4},396:{4},270:{0,4},420:{0,4}})
    binary.update({250:(2,0),280:(2,0)})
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
    _,pair=tag.split("-")
    points={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2*s,0),42:(0,1),
            60:(2*h,0),66:(0,1),70:(0,0),100:(2*p,0),126:(0,1),250:(0,0),330:(0,1)}
    points[150]=(0,0)
    if str(q%4) in pair:points[210]=(0,1)
    active={m for m,(x,y) in points.items()
            if (2*q-x)%gcd(m,16)==0 and (z+3*j-y)%gcd(m,27)==0}
    assert 70 in active
    low=[gcd(m,385**3) for m in active-{70,210,330}]
    row=sum(1000//w for w in low if w%5==0),low.count(7),low.count(11)
    a,b,(c,t,_)=check.position(z,q,j,0,check.code_for(tag)[7:]+(False,))
    assert row==(a,b,c) and t==int(210 in active) and z==int(330 in active)
    return row+(t,)


@cache
def direct(z,caps,entry,full):
    a,b,c,t=entry
    d,e,f=(Q(x,1000) for x in caps)
    v,r,s=(1/(g*(1-x)) for g,x in zip((5,7,11),(d,e,f)))
    U=1-min(1-v,max(0,(Q(a,1000)-d)/(1-d)))
    V=min(Q(1),r*(7-b))
    W=min(Q(1),s*(11-c))
    Y=min(Q(1),r*(6-b))
    Z=min(Q(1),s*(10-c))
    delta,eps=V-Y,(W-Z)*(z and not full)
    if full:
        assert t==1
        T=min(2*v,U)
    else:
        rem=max(0,d-Q(a,1000))/(1-d)
        T=0
        for i in range(1+t):
            saved=min(rem,Q(4,5)*v)
            T+=v-saved
            rem-=saved
    assert (1+t)*delta<=V-r
    pure=U*(V-delta)*(W-eps)+(U-T)*delta*(W-eps)+(U-v)*V*eps
    vals={}
    for i,j,k in product(range(2),repeat=3):
        if i or not all((1-v,1-r,1-s)):
            ans=Q(1)
            for bit,g,p in zip((i,j,k),(v,r,s),(U,V,W)):
                if not bit and g<1:ans*=(p-g)/(1-g)
        else:
            X=U-v
            R=1-r if j else V-r
            S=1-s if k else W-s
            D=0 if j else delta
            E=0 if k else eps
            raw=(X*(R-D)+(U-T-v)*D)*(S-E)+(U-2*v)*R*E
            ans=max(0,raw)/((1-v)*(1-r)*(1-s))
        vals[i,j,k]=ans
    return 1-U,vals,pure


@cache
def compare(z,l,u,caps,tag):
    code=check.code_for(tag)
    H,W,P,C=check.envelope(z,l,u,caps,code)

    if z>=3:
        assert not W and not P and not any(H[0]+H[1])
        return
    full=z==1 and all(str(t%4) in tag[4:] for t in range(u,8,2**(l-1)))
    assert full==check.full(z,l,u,code)
    rows=[[direct(z,caps,physical(tag,z,q,j),full) for q in range(u,8,2**(l-1))] for j in range(9)]
    def mean(v):
        return sum(v,Q())/len(v)
    def band(seq,a):
        n=2**(4-a)
        return mean(seq[n//2:n])
    for a in range(l,5):
        for row in rows:
            h=band(sorted(r[0] for r in row),a)
            assert H[0][a-1]==H[1][a-1]==h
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
    tags=set(check.tags)
    assert tags=={o+"-"+s for o in ("101","111") for s in ("01","03","13")}
    translated=set()
    for tag in tags:
        translated.add(tag)
        translated.add(tag[:4]+"".join(sorted(tag[4:].translate(str.maketrans("02","20")))))
    assert translated=={o+"-"+s for o in ("101","111") for s in ("01","03","12","13","23")}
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
        unions=0
        for key in keys:
            _,z,l,u,a,b,c,order=key
            assert all(m in order for m in (150,210,420))
            full,req=check.request(key,code,cut)
            compare(z,l,u,(a,b,c),tag)
            if full:
                unions+=1
                assert z==1
                vs=[physical(tag,z,t,0) for t in range(u,8,2**(l-1))]
                assert all(x[-1] for x in vs)
                U=[1-direct(z,(a,b,c),x,True)[0] for x in vs]
                v=Q(200,1000-a)
                for rank in range(l,5):
                    n=2**(4-rank)
                    row=sorted(U,reverse=True)[n//2:n]
                    head=sum(min(x,2*v) for x in row)/len(row)
                    rest=sum(row,Q())/len(row)-head
                    one,two=req[-1]
                    for r in range(2):
                        assert one[r][rank-1]==1-head and two[r][rank-1]==rest,(tag,z,l,u,rank,row,one,two,head,rest)
                continue
            absent,depths,job=req
            hits=[]
            for t in range(u,8,2**(l-1)):
                hits.append(z==0 or (z==1 and str(t%4) in tag[4:]))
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
        expected[tag]=len(keys),unions
    print("fees",fees,"residues",masks,"profiles",compare.cache_info().currsize)
    print("comparisons",len(expected),"records",sorted(records.items()))
    print("unions",sum(v[1] for v in expected.values()))
    for mode in ("fast","signed"):
        path=check.here/(mode+".txt")
        header,*rows=path.read_text().splitlines()
        assert header=="case tests union margin"
        data=[r.split() for r in rows]
        assert list(expected)==[r[0] for r in data]
        for tag,n,o,r in data:
            assert expected[tag]==(int(n),int(o))
            assert int(r)>0
        print(mode,"minimum",*min((int(r[-1]),r[0]) for r in data))
    print("PASS")


if __name__=="__main__":
    run()
