"""Private residues in six columns. Standard library only."""
from functools import cache
from itertools import combinations_with_replacement, product
from math import comb
from distinct import capacity, extra

if not __debug__:
    raise RuntimeError("Enable assertions")


def ways(u,v,mask):
    # Costs count whole columns, binary strips, ternary strips, points.
    # A single whole column is always sufficient.
    moves={(1,0,0,0)}
    for binary in range(-1,u):
        for ternary in product((0,1),repeat=v):
            left=sum(mask[i*v+j] and i!=binary and not ternary[j]
                     for i,j in product(range(u),range(v)))
            if left<=1:
                moves.add((0,int(binary>=0),sum(ternary),left))
    return tuple(sorted(m for m in moves if not any(
        m!=n and all(x<=y for x,y in zip(n,m,strict=True)) for n in moves)))


@cache
def types(u,v):
    # Group masks having exactly the same minimal covers.
    # Only the smallest number of positions in each group is needed.
    weight={}
    for mask in product((0,1),repeat=u*v):
        options=ways(u,v,mask)
        weight[options]=min(sum(mask),weight.get(options,1+u*v))
    return sorted((size,options) for options,size in weight.items())


@cache
def fill(view,stock):
    if not view:return True
    for use in view[-1][1]:
        left=tuple(x-y for x,y in zip(stock,use,strict=True))
        if min(left)>=0 and fill(view[:-1],left):return True
    return False


def threshold(p):
    b,t,w,a,c,n=p
    u,v=2-b,3-t
    assert a<=1 and n==1 and min(u,v)>=1
    forms=types(u,v)
    count=0
    best=1+6*u*v
    for view in combinations_with_replacement(forms,6):
        count+=1
        size=sum(i for i,_ in view)
        if size<best and not fill(view,(w,a,c,n)):best=size
    assert count==comb(len(forms)+5,6) and best<=6*u*v
    return count,best,(6*best+u*v-1)//(u*v)


def main():
    profiles=[p for p in product(*(range(k+1) for k in (1,1,3,1,4,1)))
              if sum(p)==9 and capacity(extra(p))<6]
    assert len(profiles)==8
    print("profile, multisets, minimum, h, k, 150 at G=60, 150 at G=F")
    totals=[]
    for p in profiles:
        count,d,h=threshold(p)
        k=(7*h+5)//6
        g60=2*h+2*k
        gf=60+2*h if capacity(p)<5 else None
        print(p,count,d,h,k,g60,gf)
        totals.append((g60,2*k,g60+2*k))
        if gf is not None:totals.append((gf,2*h,gf+2*h))
    minima=tuple(map(min,zip(*totals,strict=True)))
    assert minima==(74,34,114)
    print("minima for 150, 100 and combined",*minima)
    print("PASS")


if __name__=="__main__":
    main()
