from itertools import product, permutations
from collections import Counter
import check
n=Counter()
for c in range(2):
  d='BC'[c]
  maps=[]
  for a in permutations(range(3)):
    if a[0]!=0 or a[c]!=c:continue
    for b in product(permutations(range(3)),repeat=3):
      if b[c][0]:continue
      maps.append([a[x%3]+3*b[x%3][x//3] for x in range(9)])
  print(d,len(maps))
  labels={}
  for tag in check.cases:
    if tag[1]!=d:continue
    y,u,e,h=map(int,tag[4:])
    for f in maps:
      labels.setdefault((f[y]%3,f[u],f[e]%3,h),[]).append(tag)
  assert len(labels)==3*9*3*2
  for x in product(range(3),range(9),range(3),range(2)):
    assert labels[x]
    n[d]+=1
print(n)
