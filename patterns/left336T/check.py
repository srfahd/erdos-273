"""Locate 336 using the relative thirds of 198 and 396."""
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from left462T import check as first
from union198T import check as joint
base,prev,six,cut=first.base,first.prev,first.six,first.cut
cell,code_for,raw=first.cell,first.code_for,first.raw
tags=("1O","0D0","0D2","3D0","3D1")+tuple(
    f"{r}F{h}{t}{u}" for r in "03" for h in "01" for t in "01X"
    for u in (("0","2") if (r,h,t)==("0","0","1") else ("",)))

def eighth(tag):
    if tag.startswith("0D") or len(tag)==5:return int(tag[-1])
    return 8

def allowed(tag,m,r,code,u,c):
    if m==336:return r%6!=4
    if m==462:return r%6==4
    if m==112 and eighth(tag)<8:return r%16==2*eighth(tag)
    if m==396 and tag[1]=="F":return r%6==4 and r%4==2*int(tag[2])
    return first.allowed(tag,m,r,code,u,c)

def position(z,t,j,k,params):
    L,b,c,n,s=first.position(z,t,j,k,params)
    tag=params[3]
    b=min(4,b+int(t%8==eighth(tag)))
    if z==1:
        if tag.startswith("3D"):c+=int(j%3==int(tag[2]))
        if tag[1]=="F" and tag[3]!="X" and j%3==int(tag[3]):
            c+=1+int(t%2==int(tag[2]))
    return L,b,c,n,s

def selector(tag,z,l,u):
    if tag.endswith("X") and z==1 and l>=2 and u%2==int(tag[2]):
        return 198,396,2

def install():
    first.install()
    six.positions=position

if __name__=="__main__":
    joint.verify(here,tags,install,code_for,allowed,selector)
