"""The quarter of 352 and the parity of 400 under the location of 198."""
from pathlib import Path
import gzip
import json
import sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from zone198DV import check as m
core,price,request,cut,t,Q=m.core,m.price,m.request,m.cut,m.t,m.Q
cases=m.cases
cell,position,code_for=m.cell,m.position,m.code_for


def allowed(n,a,code,u,c):
    if n in (198,396):return a%6==5
    if n==352 and code[14]=='A':return a%8!=2*int(code[-2][0])
    if n==400 and code[14]=='B':return a%2==1
    return m.allowed(n,a,code,u,c)


def install():
    m.install()
    core.allowed=allowed


def weights():
    with gzip.open(here/'weights.gz') as stream:data=json.load(stream)
    assert set(data)=={m.m.source(tag[:5]) for tag in cases}
    for tag in cases:yield tag,data[m.m.source(tag[:5])]


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base credit margin")
    for tag,cert in weights():
        result=m.compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
