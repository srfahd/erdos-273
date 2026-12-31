"""Audit auxiliary positions and all overlaps against original addresses."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from export import position,m
from itertools import product
from math import gcd
from collections import Counter
if not __debug__: raise RuntimeError("Enable assertions")

def orbits():
    tags=Counter()
    for q,r,s,h,y,d in product(range(4),range(3),(0,2,3),range(9),range(3),'GU'):
        def flip(t):
            return t^2 if (s==2 or s==3 and q==2) and t%2==0 else t
        assert flip(1)==1 and flip(3)==3
        assert all(((i-j)%b==0)==((flip(i)-flip(j))%b==0)
                   for i,j,b in product(range(16),range(16),(2,4,8,16)))
        reverse=(h-r)%3==2 or ((h-r)%3==0 and (y-r)%3==2)
        def move(j):
            row=(j%3-r)%3
            if reverse:row=(-row)%3
            return 3*((j//3-h//3)%3)+row
        assert move(r)%3==0 and move(h) in (0,1)
        assert all(((i-j)%b==0)==((move(i)-move(j))%b==0)
                   for i,j,b in product(range(9),range(9),(3,9)))
        tag=str(flip(q))+str(move(h))+d+str(move(y)%3)+str(flip(s))
        tags[tag]+=1
    assert set(tags)=={k.replace('F',d) for k in m.tags for d in 'GU'}
    print('placements',sum(tags.values()),'tags',len(tags))
    return tags

def counts(z,t,j,tag):
    code=m.code_for(tag)
    dest={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),
          60:(0,0),66:(0,1),88:(2*int(tag[0]),0),100:(2,0),126:(0,1),150:(0,0)}
    dest[270]=dest[250]=(0,0)
    dest[378]=(0,1+3*int(tag[1]))
    dest[198]=(0,1+3*int(tag[3]))
    active={m for m,(x,y) in dest.items()
            if (2*t-x)%gcd(m,32)==0 and (3*j+z-y)%gcd(m,27)==0}
    omitted=150 in active and t%4==int(tag[-1])
    if omitted:active.remove(150)
    uwu=tag[2]=='G'
    forbidden=int(not omitted and 100 in active)+int(not uwu and 150 in active)
    overlap=0
    if uwu and not omitted and 270 in active:
        forbidden=4
        if 100 in active:
            overlap=40
            active.remove(100)
    low=[gcd(m,385**3) for m in active]
    total=sum(1000//w for w in low if w%5==0)
    result=total,low.count(7),low.count(11),forbidden,overlap,z,0
    assert result==position(z,t,j,0,code[14:])
    return result

if __name__=='__main__':
    tags=orbits()
    records=Counter()
    for tag in tags:
        for z,t,j in product(range(2),range(16),range(9)):
            row=counts(z,t,j,tag)
            records[tag[2],tag[-1],row[3],row[4]]+=1
    print('cells',sum(records.values()))
    print(sorted(records.items()))
    print('PASS')
