"""Integer comparisons on the projected grid after restricting the digit of 70."""
from pathlib import Path
from math import gcd
import sys
import json,gzip

if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from restrict70W import check as m
from support101W import check as prior
from gridDV.grid import live
core,cut,t=m.core,m.cut,m.t
price,request,cell=m.price,m.request,m.cell
L=10**13
axes=(180,240,280,336,352,396,400,420,600)
tags=("T00","T02","F30","T30")


def read_support():
    lines=(prior.here/"signed.txt").read_text().splitlines()
    start=lines.index("label absence divisor residues")+1
    common={}
    for line in lines[start:-1]:
        n,margin,d,*r=map(int,line.split())
        assert margin>0 and gcd(n,144)%d==0
        common[n]=(d,set(r))
    assert len(common)==25 and set(axes)<=common.keys()
    cases={tag:common.copy() for tag in tags}
    for line in lines[lines.index("case label divisor residues")+1:start-2]:
        key,m,d,*r=line.split()
        n=int(m)
        for tag in tags:
            if key=="L"+tag[1:]+"9":
                assert n in axes and gcd(n,144)%int(d)==0
                cases[tag][n]=(int(d),set(map(int,r)))
    return cases


support=read_support()


def allowed(n,a,code,u,c):
    if not m.allowed(n,a,code,u,c):return False
    if n==240 and a%6:return False
    local=support[code[-3]]
    if n not in local:return True
    d,r=local[n]
    return a%d in r and any((a-x)%gcd(144,n)==0 for x in live)


def code_for(tag):
    assert tag in tags
    code=prior.code_for("L"+tag[1:]+"9")
    return (*code[:-2],tag,*code[-2:])


def install():
    m.install()
    core.allowed=allowed


def compare(tag,cert,bounds,label):
    code=code_for(tag)
    tests=[(k,v) for k,v in cert if k[0]=="p"]
    jobs={r:price(r) for r in {request(k,code,cut) for k,v in tests}}
    assert not any(t.envelope(z,l,u,(d,e,f),code)[3]
                   for (_,z,l,u,d,e,f,order),v in tests)
    data={}
    def report(prices,w,gap):
        assert w==sum(v for k,v in tests)
        gain={}
        for n in axes:
            d=gcd(n,48)
            f=prices[n]
            R=[x for x in range(gcd(n,144)) if allowed(n,x,code,None,cut)]
            top=max(f[x] for x in R)
            assert all(f[x]>=0 for x in R)
            gain[str(n)]={str(i):min((top-f[x])*L//(core.S*w) for x in R if x%d==i)
                          for i in sorted({x%d for x in R})}
        data.update(source=label,tests=len(tests),base=gap*L//w,gain=gain)
    core.check(code,cut,None,cert,bounds,jobs,report=report)
    return data


def weights():
    before=prior.weights()
    with gzip.open(here/"weights.gz") as stream:new=json.load(stream)
    assert set(new)==set(tags)
    for tag in tags:
        yield tag,"support",before["L"+tag[1:]+"9"]
        if tag in ("T00","T02"):yield tag,"ternary",m.weights()["C"+tag[1:]]
        yield tag,"extra",new[tag]


def run(bounds):
    result={tag:[] for tag in tags}
    for tag,label,cert in weights():
        result[tag].append(compare(tag,cert,bounds,label))
    return result


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print(json.dumps(run(bounds),indent=1))
