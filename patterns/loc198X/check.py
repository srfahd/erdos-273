"""Force 198 into the progression of 42 when 270 has even residue."""
from pathlib import Path
from functools import cache
import gzip
import json
import sys
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from markSmall60V import check as m
from markRightFV import check as mark
from supportX60V import check as source
Q,t,core,cut,six=m.Q,m.t,m.core,m.cut,m.six
price,request=m.price,m.request
# The last two coordinates are the quarter of 280 and the eighth of 336.
# 9 means unspecified. 8 at 336 tests the complement of R1 on H.
cases=("0XL099","1XL099","3XL099","0XL298","0XL209","0XL292",
       "0XL220","0XL224","0XL226")


@cache
def table():
    data=(source.here/"signed.txt").read_text().splitlines()
    assert data[9]=="m divisor allowed residues" and data[-1]=="PASS"
    result={}
    for line in data[10:-1]:
        n,d,*S=map(int,line.split())
        assert n not in result and 144%d==n%d==0
        result[n]=(d,set(S))
    assert len(result)==14
    return result


def code_for(tag):
    assert tag in cases
    code=m.code_for(tag[:4])
    return (*code[:14],int(tag[4]),int(tag[5]),*code[14:])


def allowed(n,a,code,v,c):
    if not m.allowed(n,a,code,v,c):return False
    if n in table():
        d,S=table()[n]
        if a%d not in S:return False
    q,i=code[14:16]
    if n==198:return a%6!=4
    if n==280:return a%4==0 and (q==9 or a%8==2*q)
    if n==336:
        if i==8:return a%12!=4
        if i!=9:return a%12==4 and a%16==2*i
    if n==420:return a%12 in (0,4,10)
    if n==462:return a%6==4
    return True


def position(z,t,j,k,params):
    q,i=params[:2]
    a,b,c,s,omit,large=m.position(z,t,j,k,params[2:])
    assert large and not s
    if z and t%8==i:b=min(4,b+1)
    return a,b,c,omit,int(t%4==q)


@cache
def cell(z,caps,a,b,c,omit,p):
    if not z and not p:return m.prev.cell(z,caps,a,b,c,0,omit,True)
    assert not omit and a+8<=448 and b<=4 and c+z<=10
    return mark.cell(z,caps,a+8,b,c,0,False,0,(p,None),shorten=False,rectangle=bool(z))


def install():
    m.install()
    six.positions=position
    six.cell=cell
    core.allowed=allowed


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)=={k[:5] if k[4]=="2" else k for k in cases}
    for k in cases:yield k,data[k[:5] if k[4]=="2" else k]


def run(tag,cert,bounds):
    code=code_for(tag)
    keys=[key for key,w in cert if key[0]=="p"]
    jobs={r:price(r) for r in {request(k,code,cut) for k in keys}}
    n,val=core.check(code,cut,None,cert,bounds,jobs)
    assert n==len(keys)
    assert all(t.envelope(z,l,u,(d,e,f),code)[3]==0 for _,z,l,u,d,e,f,order in keys)
    print(tag,n,val,flush=True)
    assert val>0


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests margin")
    for tag,cert in weights():run(tag,cert,bounds)
