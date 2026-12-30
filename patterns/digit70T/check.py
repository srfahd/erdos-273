"""Testing both digits of 270 when 70 and 210 agree with 100 at 5."""
from fractions import Fraction as Q
from functools import cache
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from left60T import check as prior
from share100T.check import bound
from union198T import check as union
base,six,cut=prior.base,prior.six,prior.cut
first,code_for,raw,prev=prior.first,prior.code_for,prior.raw,prior.prev
choices=("00","10","11")
tags=("D0","D1","D3","F00","F02","F10")+tuple("F30"+v for v in choices)
tags+=("F3100","F3101","F3102","F3110")+tuple("F3111"+v for v in choices)+("F3112",)


def eighth(tag):
    if tag in ("D0","D1"):return 8
    if tag[1]=="3":return 0
    return int(tag[2])


def slot(tag):
    if tag.startswith("F30") or len(tag)==7:return tuple(map(int,tag[-2:]))
    return 9,2


def allowed(tag,m,r,code,u,c):
    if m==180:return r%12 not in (4,6)
    if m==112:return r%4==0 if eighth(tag)==8 else r%16==2*eighth(tag)
    if m==396 and tag.startswith("F31"):return r%6==4 and r%4==2*int(tag[3])
    if m==420 and slot(tag)!=(9,2):
        v,h=slot(tag)
        return r%6==4*v and r%4==2*h
    return prior.allowed(tag[1:],m,r,code,u,c)


def position(z,t,j,k,params):
    L,b,c,n=first.position(z,t,j,k,params[:3]+params[-2:])
    tag=params[3]
    b=min(4,b+int(t%8==eighth(tag)))
    c+=int(t%4==int(tag[1]))
    if tag.startswith("F3"):
        c+=int(z==1 and j%3==int(tag[2]))
    if tag.startswith("F31"):
        c+=int(z==1 and (t%2,j%3)==tuple(map(int,tag[3:5])))
    n=min(n+int((z,t%2)==slot(tag)),6-b)
    D=tag[0]=="D"
    s=0
    loss=t%2+int(z==0 and D)
    if z==0 and j==0:
        if D and t%4==1:s=160
        if not D and t%4==3:s=40
        if not D and t%2==0:loss=4
    if L-s>800:loss=0
    return L,b,c,n,s,loss


@cache
def cell(z,caps,a,b,c,n,s,loss):
    if a-s>800:
        assert not loss
        return prior.cell(z,caps,a,b,c,n,s)
    assert not s
    return bound(z,caps,a,b,c,n,loss)


def selector(tag,z,l,u):
    if tag=="F3112" and z==1 and l>=2 and u%2==1:
        return 198,396,2


def install():
    first.install()
    six.positions=position
    six.cell=cell


if __name__=="__main__":
    union.verify(here,tags,install,code_for,allowed,selector)
