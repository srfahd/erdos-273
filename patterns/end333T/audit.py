"""Independent orbit enumeration and regeneration of the local coefficients."""

from collections import Counter
from functools import cache
from itertools import product
from math import gcd
import gzip
import json

if __package__:
    from . import check
else:
    import check
from octQ0 import audit as octets

if not __debug__:
    raise RuntimeError("Enable assertions")


def classify(a,b,c,split):
    # Residues of 112, 88, 352 modulo 16, 8, 32 respectively.
    if a%2:
        return "S"
    u = a//2
    mask = u if u%2==0 else u&4
    perm = [t^mask if t%2==u%2 else t for t in range(16)]
    h = perm[u]
    q = perm[b//2]%4
    assert h in (0,1,3)
    branch = "H"+str(h) if h else "Q"+str(q)
    if split and branch=="Q2":
        if c%2:
            branch += "S"
        else:
            t = perm[c//2]
            s = t%4 if t%4 else t%8
            perm = [y^(s^t) if y%4==t%4 else y for y in perm]
            assert perm[c//2]==s and s<=4
            branch += str(s)
    assert sorted(perm)==list(range(16))
    assert perm[u]%8==h and perm[b//2]%4==q
    assert all(x%2==y%2 and (x%4==1)==(y%4==1) for x,y in enumerate(perm))
    for k in (2,4,8):
        assert all(y%k==perm[x%k]%k for x,y in enumerate(perm))
    return branch


def addresses(code,cut):
    slot,tag = code[14:]
    binary = {10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),70:(2,0),
              88:(2,0),100:(4,2),250:(2,0)}
    binary[112] = (2,1) if tag=="S" else (16,0 if tag[0]=="Q" else 2*int(tag[1]))
    if tag[0]=="Q":
        binary[88] = (8,2*int(tag[1]))
    if slot<99:
        binary[352] = (2,1) if slot==16 else (32,2*slot)
    if cut[-1]=="D":
        binary[256] = (2,0)
    region = {30:0,42:4,60:4,66:4,126:4,150:0,198:4,210:4,270:0}
    labels = set(check.core.mixed) | set(check.core.domain(cut)[0][1])
    assert not labels.intersection((96,108,162,192,486))
    assert (256 in labels)==(cut[-1]=="D")
    assert set(binary) | set(region) <= labels
    count = 0
    for m in sorted(labels):
        g = gcd(144,m)
        d,a = binary.get(m,(1,0))
        expected = {x%g for x in range(a,288,d) if m not in region or x%6==region[m]}
        assert expected=={r for r in range(g) if check.core.allowed(m,r,code,None,cut)}
        count += g
    return count


@cache
def counts(z,t,j,tag,slot):
    dest = {10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),
            60:(2,1),66:(0,1),70:(0,0),100:(2,0),126:(0,1),150:(0,0),
            210:(0,1),250:(0,0),270:(0,0)}
    if tag!="S":
        dest[112] = (0 if tag[0]=="Q" else 2*int(tag[1]),0)
    if tag[0]=="Q":
        dest[88] = (2*int(tag[1]),0)
    if slot<16:
        dest[352] = (2*slot,0)
    active = {m for m,(x,y) in dest.items()
              if (2*t-x)%gcd(m,32)==0 and (3*j+z-y)%gcd(m,27)==0}
    assert len(active & {70,210})==1+z
    low = [gcd(385**3,m) for m in active-{70,210}]
    assert set(low)<={5,25,125,7,11}
    row = sum(1000//w for w in low if w%5==0),low.count(7),low.count(11)
    assert (*row,0,0)==check.positions(z,t,j,0,(slot,tag))
    return row


def verify(cut,tags,here):
    check.install()
    split = cut=="333T"
    nominal = Counter(classify(a,b,c,split)
                      for a,b,c in product(range(16),range(0,8,2),range(32)))
    assert sum(nominal.values())==2048
    print(cut,"nominal",sorted(nominal.items()))
    if split:
        assert nominal.pop("S")==1024 and nominal.pop("Q0")==128
    assert set(nominal)==set(tags)
    e = int(cut[-1]=="T")
    moved = int(cut[2]=="5")
    widths = {3:[48-e]*(14+moved)+[16-e]*27,5:[36-e]*(54-moved)}
    for z in widths:
        assert check.core.domain(cut)[z][0]==(tuple(widths[z]),5)
    full = locations = 0
    expected = []
    prefix = "" if split else cut
    for tag in tags:
        code = check.code_for(tag)
        locations += addresses(code,cut)
        octets.counts = lambda z,t,j,branch: counts(z,t,j,branch,code[14])
        cert = json.load(gzip.open(here/(prefix+tag+".gz")))
        keys = [k for k,v in cert if k[0]=="p"]
        grouped = 0
        for key in keys:
            _,z,l,u,d,e,f,order = key
            if z>=3:
                assert l==1 and u==0 and z in widths
            else:
                full += octets.compare(z,l,u,(d,e,f),code)
            _,group = check.first.request(key,code,cut)
            assert group == (z==1 and 2000<=7*(1000-e))
            grouped += group
        expected.append((tag,len(keys),grouped))
    print("projections",locations,"cells",full,"tests",sum(n for _,n,g in expected),
          "grouped",sum(g for _,n,g in expected))
    for mode in ("fast","signed"):
        rows = [s.split() for s in (here/(mode+".txt")).read_text().splitlines()[1:]]
        if not split:
            rows = [r[1:] for r in rows if r[0]==cut]
        assert expected==[(t,int(n),int(g)) for t,n,g,a,b,c in rows]
        assert all(int(a)+int(b)==int(c)>0 for t,n,g,a,b,c in rows)
        print(mode,"minimum",*min((int(r[-1]),r[0]) for r in rows))


if __name__=="__main__":
    verify(check.cut,check.profiles,check.here)
    print("PASS")
