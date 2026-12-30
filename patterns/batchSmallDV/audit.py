"""Independent reconstruction on physical cells before sorting."""
from functools import cache
from itertools import product
from pathlib import Path
from collections import Counter
import json,gzip,sys
if not __debug__:raise RuntimeError("Enable assertions")
where=Path(__file__).resolve().parent
import export as joint
from markSmall60V import audit as old
m=joint.m
Q=m.Q
stats=Counter()

@cache
def direct(z,caps,entry):
 a,b,c,s,omit,large,p=entry
 actual=joint.cell(z,caps,*entry)
 if not z and not p:
  return old.direct(z,caps,(a,b,c,s,omit))
 d,e,f=caps
 v,x,y=(Q(1000,n*(1000-cap)) for n,cap in zip((5,7,11),caps))
 assert a<=640 and not omit and b<=4 and c+z<=10
 assert v<1 and x<1 and y<1
 assert not z or 2*x<=1
 U=min(Q(1),Q(1000-a,1000-d))
 V=min(Q(1),(7-b)*x)
 W=min(Q(1),(11-c)*y)
 L=min(Q(1),(11-c-z)*y)
 Y=min(V,(6-b-z)*x)
 A=p*min(max(Q(),V-(6-b)*x),Y-x)
 T1=min(v,max(v/5,Q(200+a-d,1000-d)))
 T2=min(v,max(v/5,Q(360+a-d,1000-d)))
 assert 0<T1<=T2<=v<=U and V>=Y>=Y-A>=x and W>=L>=y
 def full(n,h,g,r,w,l):return (n-v)*h*w+(v-T2)*h*l+(T2-T1)*(h-r)*l+T1*(g-r)*l
 pure=full(U,V,Y,A,W,L)
 widths={}
 for i,j,k in old.octets.bits:
  h,g,r=(1,1,0) if j else ((V-x)/(1-x),(Y-x)/(1-x),A/(1-x))
  w,l=(1,1) if k else ((W-y)/(1-y),(L-y)/(1-y))
  widths[i,j,k]=h*w if i else max(Q(),full(U-v,h,g,r,w,l)/(1-v))
 if s:
  assert (a,s,z)==(600,40,0)
  stats['overlap',d<=600]+=1
  cre=Q(max(0,640-max(600,d)),1000-d)
 else:cre=Q()
 stats['saturated',b+1+z+p>6]+=1
 assert actual==(1-U,tuple(widths[k] for k in old.octets.bits),pure,cre),(z,caps,entry,actual,widths,pure,cre)
 return 1-U,widths,pure,cre

@cache
def counts(z,t,j,tag,q,i):
 a,b,c,s,omit=old.counts(z,t,j,tag)
 n=2*t+32*next(k for k in range(3) if (2*t+32*k-z)%3==0)
 assert n%3==z
 p=int((n-2*q)%8==0)
 b+=int((n-2*i)%16==0 and n%3==1)
 code=m.code_for(tag)
 entry=joint.position(z,t,j,0,((q,i),*code[14:]))
 assert entry==(a,b,c,s,omit,False,p)
 return entry

def run():
 m.install()
 m.core.allowed=joint.allowed
 m.six.positions=joint.position
 m.six.cell=joint.cell
 old.octets.geometry=old.previous.geometry
 old.octets.check=m.t
 old.octets.direct=direct
 weights=dict(m.weights())
 more=json.load(gzip.open(where/'more.gz'))
 for tag in joint.first.tags:
  code=m.code_for(tag)
  key=tag.replace('C','B')
  positions=[]
  for q,i in product((0,2),range(0,8,2)):
   if i==int(tag[-1]):continue
   local=(*code[:14],(q,i),*code[14:])
   assert int(tag[-1])==code[-4]
   old.octets.counts=lambda z,t,j,slot:counts(z,t,j,tag,q,i)
   for cert in (weights[tag],more['p'][key],more['q'][key]):
    for k,v in cert:
     if k[0]!='p':continue
     _,z,l,u,d,e,f,order=k
     stats['tests']+=1
     stats['cells']+=old.octets.compare(z,l,u,(d,e,f),local)
   positions.append((q,i))
  assert len(positions)==6
  print(tag,stats['tests'],stats['cells'],flush=True)
 print(sorted(stats.items(),key=lambda x:str(x[0])))
 print("PASS")
if __name__=="__main__":run()
