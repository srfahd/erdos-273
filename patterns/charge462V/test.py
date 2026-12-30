"""Finite exact test of the lower bound for loss with N_11>=1."""
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")


def test():
    count=0
    nonzero=both=stronger=0
    for p,q in product((0,100,143,163,200,248,286,306,400,500,714,857),(0,91,182,196,273,286,400,500,727,909)):
        # Normalize by v7*w11 so lengths are in single-column units.
        A,B=7000-7*p,11000-11*q
        for b,c in product(range(7),range(11)):
            a=max(0,1000*b-7*p)
            h=max(0,1000*c-11*q)
            def credit(i,j):
                return max(0,1000-max(0,7*p-1000*(b+i))-max(0,11*q-1000*(c+j)))
            k0=credit(0,0)
            k1=credit(1,0)-k0
            k2=credit(0,1)-k0
            assert k0>=0 and k1>=0 and k2>=0 and k0+k1+k2<=credit(1,1)<=1000
            cheaper=max(0,1000**2-B*max(0,7*p-1000*b)-A*max(0,11*q-1000*c))
            assert cheaper<=1000*k0
            stronger+=cheaper<1000*k0
            nonzero+=k0>0
            both+=k1>0 and k2>0
            for i,j in product(range(3),range(2)):
                x,y=1000*(b+i)-7*p,1000*(c+j)-11*q
                X,Y=min(max(x,0),A-1000),min(max(y,0),B-1000)
                K=(k0+k1*(i>0)+k2*(j>0))*1000
                T=max(l*x+r*y+min(l,1000)*min(r,1000) for l,r in product([0,1000,B],[0,1000,A]))
                T+=a*h-h*max(0,x)-a*max(0,y)
                assert T>=X*B+Y*A-X*Y+K+(X-a)*(Y-h)
                assert (A-X)*(B-Y)>=K
                count+=1
    print(count,nonzero,stronger,both)
if __name__=="__main__":test()
