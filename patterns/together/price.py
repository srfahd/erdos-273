"""Grouped mixed costs on the part of a strip occupied by 210."""
from functools import cache
from sixQuarters import check as prev
from ctypes import c_int,c_int64
import sys
from pairedFast import accel
from loss0100 import fast

def together(job,depth):
    shape,caps,order,bands=job
    assert len(caps)==3 and all(type(d)==int and 0<=p*d<=1000*(p-1)
                                for p,d in zip((5,7,11),caps))
    assert 7*(1000-caps[1])>=2000 and depth in (1,2,3)
    assert len(bands)==2 and all(len(row)==4 for row in bands)
    assert all(0<=x<=accel.losses(caps[0])[4] for row in bands for x in row)
    assert len(order)==len(accel.mixed) and set(order)==set(accel.mixed)
    order=(70,210)+tuple(m for m in order if m not in (70,210))
    def entry(m):
        r=accel.mixed[m]
        if m==150:return (2,*r[1:])
        if m==210:return (depth,*r[1:])
        return r
    labels=(c_int*(5*len(order)))(*(v for m in order for v in entry(m)))
    scale,events=accel.events(shape,bands)
    den=accel.area*scale*78125*117649*161051
    for d in caps:
        den*=1000-d
    raw=dict.fromkeys(order,0)
    for paired,method in enumerate((fast.price,accel._pair)):
        data=[v for j in range(0,len(events),4) if (events[j]>=depth)==paired
              for v in events[j:j+4]]
        if not data:
            continue
        ev=(c_int64*len(data))(*data)
        totals=(c_int64*(2*len(order)))()
        if method(*caps,labels,len(ev)//4,ev,totals):
            raise ArithmeticError("Invalid grouped request")
        values=bytes(totals)
        for i,m in enumerate(order):
            raw[m]+=int.from_bytes(values[16*i:16*i+16],sys.byteorder,signed=True)
    assert min(raw.values())>=0 and raw[210]==0
    return {m:(v*accel.S+den-1)//den for m,v in raw.items()}


def paired(e):
    return 7*(1000-e)>=2000

@cache
def price(req):
    absent,depths,job=req
    if 210 in absent or not paired(job[1][1]):
        return prev.price(req)
    assert absent==(150,)
    costs=[together(job,d) for d in depths]
    n=len(costs)
    return {m:0 if m==150 else (sum(r[m] for r in costs)+n-1)//n for m in costs[0]}
