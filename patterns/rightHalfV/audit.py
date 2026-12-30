"""Independent projections for the three half restrictions and the two regional tests."""
from itertools import product
from math import gcd
import check
from right600V import audit as previous

if not __debug__:
    raise RuntimeError("Enable assertions")


def coverage():
    cases=set()
    for omitted,r,m in product((0,2,3),range(4),(112,280,420,396,462)):
        swap=omitted==0 or (omitted==3 and r==2)
        q=r^2 if swap and r%2==0 else r
        a="012" if omitted==3 else "013"
        cases.add(f"{a}-{q}-6089{m}")
    assert len(cases)==len(check.tags)==35 and cases==set(check.tags)


def project(tag):
    a,q,s=tag.split("-")
    code=check.code_for(tag)
    assert code[7:]==(1,1,1,int(q),s,tuple(map(int,a)),(0,1,2,3))
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),70:(2,0),
            88:(8,2*int(q)),100:(4,2),112:(2,0),250:(2,0),280:(2,0)}
    zones={30:{0},42:{4},60:{0},66:{4},126:{4},150:{0},198:{4},210:{4},240:{0,4},
           270:{4},330:{4},336:{0,4},378:{4},420:{0,4},600:{0,4}}
    target=m=int(s[4:])
    if m in (396,462):
        zones[m]={0,1,2,3,5}
        binary[112]=binary[280]=(4,0)
    else:
        binary[m]=(4,2)
        if m==420:zones[420]={0}
    labels=set(check.core.mixed)|set(check.core.domain(check.cut)[0][1])
    assert (set(binary)|set(zones))<=labels
    count=0
    for m in labels:
        d,r=binary.get(m,(1,0))
        choices=zones.get(m,range(6))
        g=gcd(m,144)
        expected={i%g for i in range(r,144,d) if i%6 in choices
                  and not (target in (396,462) and m==420 and i%6==0 and i%4==2)}
        assert expected=={i for i in range(g) if check.allowed(tag,m,i,code,None,check.cut)}
        count+=g
    return count


if __name__=="__main__":
    previous.run(check,coverage,project,check.certificates())
