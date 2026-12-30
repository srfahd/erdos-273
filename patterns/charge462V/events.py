"""Check the marked pair inequality at all admissible patterns in a sample of caps."""
from itertools import product


if not __debug__:
    raise RuntimeError("Enable assertions")


def test(cross_first=False):
    count=clipped=reduced=0
    for p,q in product((0,100,143,163,200,248,286,306,400,500,714,857),
                       (0,91,182,196,273,286,400,500,727,909)):
        A,B=7000-7*p,11000-11*q
        for b,c in product(range(5),range(10)):
            def X(i):return max(0,1000*(b+i)-7*p)
            def Y(i):return max(0,1000*(c+i)-11*q)
            def K(i,j):return 1000*max(0,1000-max(0,7*p-1000*(b+i))-max(0,11*q-1000*(c+j)))
            a,h=X(0),Y(0)
            F=Y(1)-h
            k0=K(0,0)
            kL=K(0,1)-k0
            for n in range(2,min(6-b,4)+1):
                groups=(2 if A>=2000 else 1,) if cross_first else range(1,min(n,A//1000,3)+1)
                for g in groups:
                    d,e=X(g)-a,X(1)-a
                    D=d+(n-g)*e
                    full=K(g,0)-k0
                    R=(A-a-D)*(B-h-F)-k0-kL
                    assert 0<=full<=R
                    if cross_first:
                        cross=min(D*F,R)
                        kE=min(full,R-cross)
                    else:
                        kE=full
                        cross=min(D*F,R-kE)
                    assert 0<=kE<=full and 0<=cross<=D*F and kE+cross<=R
                    den=D*F or 1
                    num=cross if D*F else den
                    clipped+=num<den
                    reduced+=kE<full
                    for first,i,j in product(range(2),range(n-g+1),range(2)):
                        P,Q=d*first+i*e,j*F
                        k=k0+kE*first+kL*j
                        x,y=1000*(b+g*first+i)-7*p,1000*(c+j)-11*q
                        T=max(l*x+r*y+min(l,1000)*min(r,1000)
                              for l,r in product((0,1000,B),(0,1000,A)))
                        T+=a*h-h*max(0,x)-a*max(0,y)
                        cap=((A-a-P)*(B-h-Q)-k)*den-num*P*Q
                        assert cap>=max(0,(A*B-T)*den)
                        for rank in (0,1):
                            M,N=A-a-1000*rank,B-h-1000*rank
                            C=((M-P)*(N-Q)-k)*den-num*P*Q
                            W=M*N-k0
                            J=(N*den-(den-num)*F)*P+den*(kE*first+M*Q+kL*j)
                            assert C<=W*den-J and J>=0
                        count+=1
    print("cross first" if cross_first else "event first",
          "patterns",count,"eta below one",clipped,"reduced kE",reduced)


if __name__=="__main__":
    test()
    test(True)
