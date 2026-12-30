"""Verify consequences of a fixed third or seventh column in equality cases."""
from ast import literal_eval
from pathlib import Path
from math import gcd
from audit import capacity, fills
from distinct import extra

if not __debug__:
    raise RuntimeError("Enable assertions")


def check():
    profiles=[literal_eval(row.removeprefix("eight present ")) for row in
              Path(__file__).with_name("distinct.txt").read_text().splitlines()
              if row.startswith("eight present ")]
    assert len(set(profiles))==len(profiles)==8
    for m,d in ((180,3),(1800,3),(70,7),(112,14)):
        assert m//gcd(m,600)==d
    excluded=[]
    for p in profiles:
        b,t,w,a,c,n=p
        assert capacity(extra((b,t+1,w,a,c,n)))==6
        if fills(2-b,3-t,5,p[2:]):
            excluded.append(p)
        assert fills(2-b,3-t,5,p[2:],True)
    assert excluded==[(0,1,3,0,4,1),(0,1,3,1,3,1)]
    print("thirds",len(profiles),"complete with five columns",len(excluded))
    print("single-hole covers",len(profiles))
    print("PASS")


if __name__=="__main__":
    check()
