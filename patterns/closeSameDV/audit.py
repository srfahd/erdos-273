"""Reconstruct the physical marks and admissible addresses in 0DS2."""
from collections import Counter
from functools import cache
from itertools import product
from math import gcd
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
if __package__:
    from . import check,pair
else:
    import check,pair
from quarterDistinctV import audit as previous
from octQ0 import audit as octets
from same112DV import audit as basic
from markSmall60V.residues import compatible
Q=check.Q


def directions(code):
    assert code[14:] == (code[14],2,'small','0D','111')
    q=int(code[14][1])
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),70:(2,0),
            88:(8,0),100:(4,2),112:(16,4),250:(2,1),
            240:(2,0),280:(8,2*q),336:(16,4),420:(2,0)}
    zones={m:{0} for m in (30,60,150,270)}
    zones.update({m:{4} for m in (42,66,126,198,210,330,378,462)})
    restrictions={}
    for path,bound,count in ((basic.base.here/'support.txt',24,39),
                              (basic.check.here/'supportD.txt',48,76)):
        seen=set()
        lines=path.read_text().splitlines()
        assert lines[-1]=='PASS'
        for line in lines[3:-1]:
            m,d,*rest=map(int,line.split())
            assert m not in seen and bound%d==0 and m%d==0
            seen.add(m)
            restrictions.setdefault(m,[]).append((d,set(rest)))
        assert len(seen)==count
    n=0
    labels=set(check.core.mixed) | set(check.core.domain(check.cut)[0][1])
    assert set(restrictions)<=labels
    for m in labels:
        g=gcd(m,144)
        actual={r for r in range(g) if check.allowed(m,r,code,None,check.cut)}
        k,i=binary.get(m,(1,0))
        expected={t%g for t in range(i,144,k) if t%6 in zones.get(m,range(6))
                  and all(t%d in R for d,R in restrictions.get(m,()))}
        assert actual==expected and actual,(m,code,actual,expected)
        n+=g
    return n


@cache
def counts(z,t,j,tag):
    p,q=map(int,tag)
    dest={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),
          60:(2,0),66:(0,1),88:(0,0),100:(2,0),126:(0,1),150:(0,0),
          70:(0,0),210:(0,1),270:(0,0),112:(4,0),330:(0,1),336:(4,1),
          198:(0,1+3*p),280:(2*q,0),462:(0,1)}
    active={m for m,(x,y) in dest.items()
            if (2*t-x)%gcd(m,32)==0 and (3*j+z-y)%gcd(m,27)==0}
    dropped={270} if {270,40}<=active else set()
    omit=60 in active
    if omit:active.remove(70)
    low=Counter(gcd(m,385**3) for m in active-dropped)
    extra=int(280 in active)
    assert low[55]==low[77]==z and low[35]==(0 if omit else 1+z+extra)
    assert low[7]<=5 and low[11]+z<=10
    assert not extra or (not omit and not dropped)
    a=sum(low[w]*(1000//w) for w in (5,25))
    result=a,low[7],low[11],200*len(dropped),omit,False,extra
    code=check.code_for(tag)
    assert check.position(z,t,j,0,code[14:])==result
    return result


@cache
def direct(z,caps,entry):
    a,b,c,s,omit,large,extra=entry
    if not z and not extra:
        H,widths,pure,credit=basic.direct(z,caps,entry[:5])
        assert check.cell(z,caps,*entry)==(H,tuple(widths[k] for k in octets.bits),pure,credit)
        return H,widths,pure,credit
    assert not s and not omit and not large and a<=640
    n=min(6-b,1+z+extra)
    d,e,f=caps
    v,r,w=(Q(1000,p*(1000-cap)) for p,cap in zip((5,7,11),caps))
    assert 0<max(v,r,w)<1 and (not z or 2*r<=1)
    M=min(Q(1),Q(1000-a,1000-d))
    U=max(M,v)
    R=lambda i:min(Q(1),r*(7-b-i))
    S=lambda i:min(Q(1),w*(11-c-i))
    V,W=R(0),S(0)
    g=min(n,1+z)
    assert g>0
    F=W-S(z)
    pieces=[V-R(g)]+[V-R(1)]*(n-g)
    D=sum(pieces)
    lengths=[min(v,max(v/5,Q(200+a+160*i-d,1000-d))) for i in range(len(pieces))]
    assert lengths==sorted(lengths) and lengths[-1]<=v
    J=sum(x*y for x,y in zip(pieces,lengths))
    k0=kE=kL=Q(0)
    cross=Q(0)
    if z:
        def corner(i,j):
            # Penalty at each axis is the unused portion below its cap.
            x=min(Q(0),b+i-Q(7*e,1000))
            y=min(Q(0),c+j-Q(11*f,1000))
            return r*w*max(0,1+x+y)
        k0=corner(0,0)
        kL=corner(0,1)-k0
        budget=(V-D)*(W-F)
        cross=min(D*F,budget-k0-kL)
        kE=min(corner(g,0)-k0,budget-cross-k0-kL)
        assert 0<=min(kE,kL,k0,cross) and k0+kE+kL+cross<=budget
    assert V-D>=r and W-F>=w and 0<=D*lengths[0]<=J<=v*D
    def adjusted(X,Y,Z):
        old=X*Y*Z-J*(Z-F)-Y*F*v
        extra=k0*X+kL*v+kE*lengths[0]+(J*cross/D if D else 0)
        return max(Q(0),old-extra)
    pure=adjusted(U,V,W)*M/U
    widths={}
    for i,j,k in octets.bits:
        X,Y,Z=U-v,V-r,W-w
        raw=Q(1)
        if i and not j and not k:raw=max(Q(),Y*Z-k0)
        elif not (i or j or k):raw=adjusted(X,Y,Z)
        elif not i and not j:raw=max(Q(),X*Y-J)
        elif not i and not k:raw=max(Q(),X*Z-v*F)
        elif not i:raw=X
        elif not j:raw=Y
        elif not k:raw=Z
        widths[i,j,k]=raw/(1 if i else 1-v)/(1 if j else 1-r)/(1 if k else 1-w)
    expect=1-U,tuple(widths[bits] for bits in octets.bits),pure,Q()
    got=check.cell(z,caps,*entry)
    assert got==expect,(z,caps,entry,got,expect)
    return 1-U,widths,pure,Q()


def placements():
    cases=Counter()
    for i,j,y,q in product(range(3),range(3),range(9),(0,2)):
        # Permute the thirds of R1, independently of the ninths of R0.
        order=(i,j,3-i-j) if i!=j else (i,(i+1)%3,(i+2)%3)
        def perm(t):
            if t%3==0:return (t-3*y)%27
            if t%3==1:return 1+3*order.index((t//3)%3)+9*(t//9)
            return t
        assert set(map(perm,range(27)))==set(range(27))
        for t in range(27):
            assert perm(t)%3==t%3 and perm(t)%9==perm(t%9)%9
        assert perm(3*y)==0 and perm(1+3*i)==1
        p=int(i!=j)
        assert perm(1+3*j)==1+3*p
        cases[str(p)+str(q)]+=1
    return cases


def pair_gains(cert,code):
    # Reconstruct the two losses by testing every residue of each label.
    direct={n:[0]*n for n in (198,462)}
    total=0
    for key,v in cert:
        if key[0]!='p':continue
        total+=v
        prices=pair.price(pair.request(key,code,pair.cut))
        for n,row in direct.items():
            for i in compatible(n,*key[1:4]):row[i]+=v*prices[n]
    gains=[]
    for n,row in direct.items():
        free={198:{0,3,4,5},462:{0,4,5}}[n]
        for i in range(n):
            assert pair.allowed(n,i,code,None,pair.cut)==(i%6 in free)
            assert pair.violation(n,i)==(i%6!=4)
        good=max(v for i,v in enumerate(row) if i%6 in free)
        bad=max(v for i,v in enumerate(row) if i%6 in free and i%6!=4)
        assert good>bad>=0
        gains.append((good-bad)//(10*total))
    return gains


def run(module):
    preliminary=module is pair
    module.install()
    octets.geometry=previous.geometry
    octets.check=check.t
    octets.direct=basic.direct if preliminary else direct
    full=locations=0
    records=Counter()
    support=Counter()
    expected=[]
    clips=Counter()
    grouped=Counter()
    weights=dict(module.weights())
    if preliminary:
        assert set(weights)=={'0DS2'} and module.targets==(198,462)
        print("preliminary pair")
    else:
        cases=placements()
        assert set(cases)==set(weights)
        print("placements",sorted(cases.items()))
    for tag,cert in weights.items():
        code=module.code_for(tag)
        assert code[0]!=code[1] and code[-4:]==(2,'small','0D','111')
        locations+=(basic.directions if preliminary else directions)(code)
        source=basic.counts if preliminary else counts
        octets.counts=lambda z,t,j,old:source(z,t,j,tag)
        keys=[k for k,v in cert if k[0]=="p"]
        records.update(k[0] for k,v in cert)
        for key in keys:
            _,z,l,u,d,e,f,order=key
            full+=octets.compare(z,l,u,(d,e,f),code)
            if z>=2:continue
            w,fixed,(zone,depths,job)=check.request(key,code,check.cut)
            if not z and l>=3 and u%4==1:
                assert w==80
                clips[w]+=1
                assert fixed==(10,30,40,60,100,150,270)
                assert not depths and order[-1]==70
                bands,H,pure=check.factors(z,l,u,(d,e,f),code)
                orig,weights0,bound,_=check.t.envelope(z,l,u,(d,e,f),code)
                assert (bands,pure)==(orig,bound)
                for (bits,k,h),value in H.items():
                    i,x,y=bits
                    g=weights0[(1,x,y),k,h]
                    assert value==(g if i else -w*g/(800-d))
            else:assert not w and not fixed
            assert z==zone
            hits=list(range(u,8,2**(l-1)))
            size=sum(not source(z,t,0,tag)[4] for t in hits)
            support[z,depths]+=1
            if not depths:
                assert not z and not size and order[-1]==70
            else:
                assert sum(min(len(hits),2**(4-h)) for h in depths)==size*len(depths)
                if size<len(hits):assert size==4 and depths==(2,) and (l,u)==(1,0)
            if z:
                assert size==len(hits) and depths==(1,)
                assert 7*(1000-e)>=2000
                for t in range(u,16,2**(l-1)):
                    for j in range(9):
                        row=source(z,t,j,tag)
                        grouped[row[1],0 if preliminary else row[6]]+=1
        credit=sum(v*check.t.envelope(z,l,u,(d,e,f),code)[3]
                   for key,v in cert if key[0]=='p' for _,z,l,u,d,e,f,order in [key])
        extra=credit*10**15//sum(v for k,v in cert if k[0]=='p')
        expected.append((tag,len(keys),extra))
    print("projections",locations,"physical cells with multiplicity",full)
    print("clips",sorted(clips.items()))
    print("records",sorted(records.items()))
    print("support",sorted(support.items()))
    print("paired cells by compulsory count and extra",sorted(grouped.items()))
    if preliminary:gains=pair_gains(cert,code)
    for mode in ("fast","signed"):
        path=check.here/(("pair-" if preliminary else "")+mode+".txt")
        rows=[s.split() for s in path.read_text().splitlines()[1:]]
        assert expected==[(t,int(n),int(y)) for t,n,x,y,*rest in rows]
        print(mode,min((int(r[-1]),r[0]) for r in rows))
        for t,n,x,y,*g,r in rows:
            assert list(map(int,g))==(gains if preliminary else [])
            assert int(x)+int(y)+min(map(int,g),default=0)==int(r)>0


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    run(pair)
    run(check)
    print("PASS")
