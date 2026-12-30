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
    zones[270]={0} if tag[5]=="L" else {4}
    if tag[-1].isdigit():binary[88]=(8,2*int(tag[-1]))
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
    if str(q%4)!=pair[0]:points[150]=(0,0)
    points[210]=(0,1)
    points[270]=(0,{"L":0,"B":1,"C":4}[tag[5]])
    if tag[-1].isdigit():points[88]=(2*int(tag[-1]),0)
    active={m for m,(x,y) in points.items()
            if (2*q-x)%gcd(m,16)==0 and (z+3*j-y)%gcd(m,27)==0}
    assert 70 in active
    low=[gcd(m,385**3) for m in active-{70,210,330}]
    row=sum(1000//w for w in low if w%5==0),low.count(7),low.count(11)
    a,b,(c,t,_)=check.position(z,q,j,0,check.code_for(tag)[7:])
    assert row==(a,b,c) and t==int(210 in active) and z==int(330 in active)
    return row+(t,)


from unionMasks.audit import direct


@cache
def compare(z,l,u,caps,tag):
    code=check.code_for(tag)
    H,W,P,C=check.b.envelope(z,l,u,caps,code)

    if z>=3:
        assert not W and not P and not any(H[0]+H[1])
        return
    full=z==1
    excess=sum(max(0,physical(tag,z,q,j)[0]-1000)
               for q in range(u,8,2**(l-1)) for j in range(9))
    assert C==Q(excess,432*(1000-caps[0]))
    rows=[[direct(z,caps,physical(tag,z,q,j),full) for q in range(u,8,2**(l-1))] for j in range(9)]
    def mean(v):
        return sum(v,Q())/len(v)
    def band(seq,a):
        n=2**(4-a)
        return mean(seq[n//2:n])
    for a in range(l,5):
        hs=sorted(band(sorted(r[0] for r in row),a) for row in rows)
        assert H[0][a-1]==hs[0]==hs[2] and H[1][a-1]==mean(hs[3:])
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
    coords=set()
    for tag in tags:
        ori=tag[:3]
        mask=int(tag[4])
        flip=lambda i:2-i if i in (0,2) else i
        for slot in ([int(tag[6])] if len(tag)>6 else range(4)):
            for site in ((0,) if tag[5]=="L" else (1,)):
                for ninth in range(9):
                    if site==1 and (ninth%3==0)!=(tag[5]=="B"):continue
                    coords.add((ori,mask,slot,site,ninth))
                    coords.add((ori,flip(mask),flip(slot),site,ninth))
    assert len(tags)==20 and len(coords)==2*4*4*2*9
    print("placements",len(coords))
    expected={}
    records=Counter()
    masks=0
    fees=diagram(cut)
    for tag in check.tags:
        masks+=supports(cut,tag)
        cert=json.load(gzip.open(check.source(tag)))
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
                def mean(row):
                    return sum(row,Q())/len(row)
                v=Q(200,1000-a)
                for rank in range(l,5):
                    n=2**(4-rank)
                    strips=[]
                    for j in range(9):
                        vs=[physical(tag,z,t,j) for t in range(u,8,2**(l-1))]
                        U=[1-direct(z,(a,b,c),x,True)[0] for x in vs]
                        row=sorted(U,reverse=True)[n//2:n]
                        head=mean([min(x,2*v) for x in row])
                        strips.append((1-head,mean(row)-head))
                    one,two=req[-1]
                    for r in range(2):
                        sub=sorted(x for x,y in strips)
                        add=sorted((y for x,y in strips),reverse=True)
                        assert one[r][rank-1]==(sub[0] if not r else mean(sub[3:]))
                        assert two[r][rank-1]==(add[0] if not r else mean(add[3:]))
                continue
            absent,depths,job=req
            hits=[]
            for t in range(u,8,2**(l-1)):
                hits.append(z<2 and str(t%4)!=tag[4+z])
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
        assert header=="case tests base excess margin"
        data=[r.split() for r in rows]
        assert list(expected)==[r[0] for r in data]
        for tag,n,p,e,r in data:
            assert expected[tag][0]==int(n) and int(p)+int(e)==int(r)
            assert int(r)>0
        print(mode,"minimum",*min((int(r[-1]),r[0]) for r in data))
    print("PASS")


if __name__=="__main__":
    run()
