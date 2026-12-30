"""Exact integer checks on generators of three cones and on projected supports."""
from itertools import product
from math import gcd

if not __debug__:
    raise RuntimeError("Enable assertions")


def rays():
    # Coordinates are (w1,w2,w3,w4,v,U), in nondecreasing order.
    checks=steps=extras=0
    for start in range(6):
        w=tuple(int(i>=start) for i in range(6))
        v,U=w[4:]
        for h in range(10):
            B=[max(0,i-h) for i in range(11)]
            G={}
            for b,n in product(range(7),range(5)):
                s=U*B[b]+sum(w[i]*(B[b+n-i]-B[b+n-i-1]) for i in range(n))
                assert s==sum(B[b+sum(x>=t for x in w[:n])] for t in range(1,U+1))
                G[b,n]=s
            for k in range(11):
                C=[max(0,i-k) for i in range(12)]
                # The two terms C G and v B F are checked separately.
                P={(b,c,n):C[c]*G[b,n] for b,c,n in product(range(7),range(11),range(5))}
                for p,s in P.items():
                    checks+=1
                    for i in range(3):
                        q=list(p)
                        q[i]+=1
                        if tuple(q) not in P:
                            continue
                        delta=P[tuple(q)]-s
                        assert delta>=0
                        for j in range(i,3):
                            r=list(q)
                            r[j]+=1
                            if tuple(r) not in P:
                                continue
                            t=list(p)
                            t[j]+=1
                            assert P[tuple(r)]-P[tuple(t)]>=delta
                            steps+=1
                # Check frozen-F increments with the optional one-third share.
                # If z=0 all F terms vanish. Here z=1.
                F=[C[c+1]-C[c] for c in range(11)]
                for b,c in product(range(7),range(11)):
                    for db in range(min(2,6-b)+1):
                        for dc in range(min(3,10-c)+1):
                            old=v*B[b]*F[c]
                            new=v*B[b+db]*F[c+dc]
                            linear=v*db*(B[b+1]-B[b])*F[c]
                            extra=v*B[b]*dc*(F[c+1]-F[c]) if dc else 0
                            assert 0<=extra<=3*(new-old-linear)
                            extras+=1
    print("generator triples",6*10*11,"points",checks)
    print("second differences",steps,"optional shares",extras)


def placements():
    # Enumerate physical cells modulo 16*27, in transformed coordinates.
    counts=0
    for m in (88,112,198,280,336,396,420):
        g=gcd(m,144)
        for r in range(g):
            if r%2 or (m%3==0 and r%3==2):
                continue
            for z,q,j in product(range(2),range(8),range(9)):
                # CRT representative of q mod eight and ninth j of region z.
                x=2*q+16*((22*(z+3*j-2*q))%27)
                assert x%16==2*q and x%27==z+3*j
                binary={88:q%4,112:q,198:0,280:q%4,336:q,396:q%2,420:q%2}
                ternary=j%3 if m in (198,396) else 0
                hit=(m%3!=0 or z==r%3)
                hit=hit and binary[m]==(r%gcd(m,16))//2
                hit=hit and ternary==(r%gcd(m,9))//3
                assert hit==((x-r)%g==0)
                counts+=1
    print("projected cell checks",counts)


if __name__=="__main__":
    rays()
    placements()
    print("PASS")
