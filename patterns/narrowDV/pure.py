"""Control the loss from pure classes on the original small domains."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import combinations,product
from math import gcd,lcm
import gzip
import json
if not __debug__:
    raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
E,m,P=check.prior,check.m,check.P
initial=(432,576,1152,1296)
other=(2592,3456,3888,10368)
J=initial+other
assert all(n%6==0 and P%n==0 and gcd(n,144)==144 for n in J)


@cache
def states(tag,z,l,u):
    # All choices of the other three physical marks in batch420DV.
    code=m.code_for(tag)
    choices=((q,i,r,4) for q,i,r in product((0,2),(0,2,4,6),(0,4,10)) if i!=code[-4])
    return {E.position(z,t,j,0,(quad,*code[14:])) for quad in choices
            for t,j in product(range(u,16,2**(l-1)),range(9))}


def budget(tag,row,cert):
    code=m.code_for(tag)
    W=Counter()
    gross=Counter()
    for k,weight in cert:
        if k[0]!='p':continue
        _,z,l,u,d,e,f,order=k
        assert weight>0
        W[z]+=weight
        fees=m.core.geometry(z,l,u,m.cut)[1]
        if z>=3:
            assert l==1 and (z,u) in ((3,0),(3,3),(5,0))
            for n in J:
                assert fees[n]*n>=m.core.S
                addresses=m.core.residues(z,l,u,144)
                assert addresses=={r for r in range(144) if r%6==z}
                assert all(E.base.allowed(n,r,code,None,m.cut) for r in addresses)
            continue
        # The sorted pure coefficient is at most the largest physical
        # coefficient. All eight address moduli equal 144.
        cap=max(E.cell(z,(d,e,f),*s)[2] for s in states(tag,z,l,u))
        price=Q(max(fees[n]*n for n in J),m.core.S)
        for r in m.core.residues(z,l,u,144):
            gross[r]+=weight*price*cap
    L=min(W[3],W[5])
    assert L>0
    saving=Q(46 if tag[0]=='0' else 48,100)
    assert max(gross.values())<=(1-saving)*L
    assert row['source']==('placements' if tag[0]=='0' else 'q')
    assert all(v>=0 for axis in row['gain'].values() for v in axis.values())
    deficit=Q(-row['base']*sum(W.values())*P,L*10**13)
    assert 0<deficit<22
    return deficit,saving


def existing():
    def read(name):
        lines=(check.here/name).read_text().splitlines()
        values={}
        for line in lines[1:-1]:
            stage,tag,n,b,credit,gap,k=line.split()
            assert stage in check.shapes and tag in check.tags
            assert int(gap)==int(b)+int(credit)>0 and int(k)>0
            assert (stage,tag) not in values
            values[stage,tag]=int(k)
        assert len(values)==36
        return {t:13*(values['N',t]+values['R',t])+values['C',t] for t in check.tags}
    table=read('fast.txt')
    assert table==read('signed.txt') and min(table.values())==377
    return table


def run():
    # Keep the original geometry here. No rows or columns are restored.
    m.install()
    original=dict(m.weights())
    with gzip.open(E.base.here/'more.gz') as stream:extra=json.load(stream)['q']
    cuts=json.loads((E.here/'cuts.json').read_text())
    previous=existing()
    for n in initial:assert E.first.support()[n]==(6,{3,5})
    print('tag loss small-extra private combined')
    totals=[]
    for tag in check.tags:
        row=cuts[tag][0 if tag[0]=='0' else 2]
        cert=original[tag] if tag[0]=='0' else extra[tag.replace('C','B')]
        D,saving=budget(tag,row,cert)
        assert int(D)<=dict(B=17,C=17,D=21,F=10)[tag[1]]
        bounds=[]
        for flags in product((0,1),repeat=len(other)):
            outside={n for n,f in zip(other,flags) if not f}
            missing=sum(P//n for n in outside)
            remaining=D-saving*missing
            if remaining<0:continue
            assert not {2592,3456,10368}<=outside
            if tag[1]=='F':assert 2592 not in outside
            incidences=sum(P//n for n in J if n not in outside)
            bounds.append((sum(flags),incidences-2*int(remaining)))
        number=min(n for n,v in bounds)
        private=min(v for n,v in bounds)
        totals.append((private,private+previous[tag]))
        print(tag,int(D),number,*totals[-1])
    assert min(v for v,t in totals)==372 and min(t for v,t in totals)==759
    pairs=((432,576),(432,1296),(576,1152),(576,256),(1152,256),
           (576,108),(432,162),(1296,162))
    assert min(P//lcm(i,j) for i,j in pairs)>21
    assert min(P//i+P//j for i,j in combinations((3456,3888,10368),2))>21
    assert [P//lcm(i,j) for i,j in ((432,1152),(576,1296),(1152,108))]==[18,12,18]
    print('PASS')


if __name__=="__main__":
    run()
