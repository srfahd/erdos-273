"""One common-digit block on a compressed ternary interval."""
from ctypes import c_int,c_int64
from functools import cache
import sys
from pairedFast import accel
from loss0100 import fast

if not __debug__:
    raise RuntimeError("Enable assertions")


@cache
def task(job,depth):
    shape,caps,order,bands=job
    assert 1<=depth<=2 and set(order)==set(accel.mixed) and len(order)==517
    assert 7*(1000-caps[1])>=2000
    assert all(type(d)==int and 0<=p*d<=1000*(p-1) for p,d in zip((5,7,11),caps))
    assert len(bands)==2 and all(len(row)==4 for row in bands)
    assert all(0<=x<=accel.losses(caps[0])[4] for row in bands for x in row)
    order=(70,210)+tuple(m for m in order if m not in (70,210))
    labels=(c_int*(5*len(order)))(*(v for m in order for v in accel.mixed[m]))
    assert labels[1]==0 and labels[6]==1
    labels[1]=labels[6]=depth
    scale,ev=accel.events(shape,bands)
    divided=[[],[]]
    for k in range(0,len(ev),4):
        assert ev[k+1]>=1
        divided[int(ev[k+1]>=depth)].extend(ev[k:k+4])
    numerators=[0]*len(order)
    for kernel,data in zip((fast.price,accel._pair),divided):
        if not data:continue
        part=(c_int64*len(data))(*data)
        totals=(c_int64*(2*len(order)))()
        if kernel(*caps,labels,len(part)//4,part,totals):raise ArithmeticError
        raw=bytes(totals)
        for i in range(len(order)):
            v=int.from_bytes(raw[16*i:16*i+16],sys.byteorder,signed=True)
            assert v>=0
            numerators[i]+=v
    den=accel.area*scale*78125*117649*161051
    for d in caps:den*=1000-d
    assert numerators[1]==0
    return {m:(v*accel.S+den-1)//den for m,v in zip(order,numerators)}
