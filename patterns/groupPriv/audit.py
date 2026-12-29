"""Independent profiles for the common-digit comparisons."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
import gzip,json

import check
from twoWeak import audit as a

if not __debug__:
    raise RuntimeError("Enable assertions")

ordinary=a.direct


@cache
def direct(z,caps,entry,union):
    assert not union
    if not z:return ordinary(z,caps,entry,False)
    assert z==1
    length,b,c=entry
    d,e,f=(Q(x,1000) for x in caps)
    v,r,s=(1/(p*(1-x)) for p,x in zip((5,7,11),(d,e,f)))
    U=min(Q(1),max(v,(1-Q(length,1000))/(1-d)))
    V=min(Q(1),r*(7-b))
    W=min(Q(1),s*(11-c))
    Y=min(Q(1),r*(5-b))
    def w(i):
        slack=max(0,d-Q(length+160*i,1000))
        return max(v/5,v-slack/(1-d))
    assert 0<w(0)<=w(1)<=v<=U and r<=Y<=V and s<=W
    widths=[]
    for i,j,k in product(range(2),repeat=3):
        q=Q(1)
        if not (i or j) and (1-v)*(1-r)*(1-s):
            signed=(U-v)*(Y-r)+(U-v-w(0))*(V-Y)
            q=max(Q(),signed)/((1-v)*(1-r))
        else:
            if not i and v<1:q*=(U-v)/(1-v)
            if not j and r<1:q*=(V-r)/(1-r)
        if not k and s<1:q*=(W-s)/(1-s)
        widths.append(q)
    pure=((U-w(0))*V+w(0)*Y)*W
    saved=w(0)*(V-Y)
    if 2*r>1:
        saved+=(w(1)-w(0))*(V-min(Q(1),r*(6-b)))
    credit=(1-W)*(U*(1-V)+saved)
    row=1-U,tuple(widths),pure,credit
    assert check.d.six.cell(z,caps,length,b,c)==row
    return row


def run():
    a.partition()
    sites=a.base.check.counts
    print("nominal choices",sum(sites[c] for c in check.cuts))
    fees=sum(a.base.diagram(c) for c in check.cuts)
    check.install()
    a.direct=direct
    masks=0
    expected={}
    records=Counter()
    for (cut,tag),path in check.manifest().items():
        code=check.prev.code_for(cut,tag)
        masks+=a.directions(cut,code)
        with gzip.open(path) as stream:
            cert=json.load(stream)
        records.update(k[0] for k,v in cert)
        keys=[key for key,w in cert if key[0]=="p"]
        grouped=0
        for k in keys:
            _,z,l,u,d,e,f,order=k
            a.compare(z,l,u,(d,e,f),code,False)
            grouped+=int(z==1 and 7*(1000-e)>=2000)
        expected[cut,tag]=len(keys),grouped
    print("fees",fees,"residues",masks,"profiles",a.compare.cache_info().currsize)
    print("comparisons",len(expected),"records",sorted(records.items()))
    print("grouped",sum(g for n,g in expected.values()))
    for mode in ("fast","signed"):
        path=check.here/(mode+".txt")
        header,*rows=path.read_text().splitlines()
        assert header=="cut case tests grouped margin"
        data=[r.split() for r in rows]
        assert list(expected)==[(c,t) for c,t,*_ in data]
        for c,t,n,g,r in data:
            assert expected[c,t]==(int(n),int(g))
            assert int(r)>0
        r,c,t=min((int(r),c,t) for c,t,n,g,r in data)
        print(mode,c,t,r)
        assert (c,t)==check.minimum
    print("PASS")


if __name__=="__main__":
    run()
