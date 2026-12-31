"""Verify the union of marks against the explicit two-axis maximum.

For each distinct input in the certificates, check the selected pair cap at
every pair of event indicators. Then maximize over the sizes and overlap
of the enlarged events by testing all endpoints, including short masses.
"""
from fractions import Fraction as Q
from itertools import product
if not __debug__:
    raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check


def profiles():
    check.install()
    cells=set()
    for tag,cert in check.weights().items():
        code=check.code_for(tag)
        for k,wt in cert:
            if k[:2]!=["p",1]:continue
            _,_,l,u,d,e,f,_=k
            for t in range(u,16,2**(l-1)):
                for j in range(9):
                    a,b,c=check.position(1,t,j,0,code)
                    cells.add(((d,e,f),a,b,c))
    return sorted(cells)


from meetDistinctV.reviewMeet import test

if __name__=="__main__":
    entries=profiles()
    values=[test(*c) for c in entries]
    print("profiles",len(entries),"pair patterns",4*len(entries))
    print("endpoint checks",sum(x for x,_,_ in values))
    print("T > r",sum(y for _,y,_ in values),"T < U",sum(z for _,_,z in values))
    print("PASS")
