"""One placement comparison and the capacities in the equality case."""
from pathlib import Path
from math import gcd,isqrt
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from massV import check as common

core,t=common.core,common.t
M=25200
D=(126,240,600,*common.special)
triple=(280,420,630)
mandatory={126,180,240,600}


def counts():
    assert len(set(D))==len(D)==20 and mandatory<=set(D)
    assert all(M%m==0 and all((m+1)%d for d in range(2,isqrt(m+1)+1)) for m in D)
    assert set(triple)<=set(D)-{126}
    assert core.mixed[420]==(2,1,1,1,0) and core.mixed[280]==(3,0,1,1,0)
    # After grouping one pair with a label other than 126, only 19 remain.
    for z in range(7):
        options={x%126 for x in range(M) if x%6==4 and x%7!=z}
        assert len(options)==18<19
    for d in D:
        if d==126:continue
        omit=min(mandatory-{126,d})
        assert len(set(D)-{126,d,omit})==17
    assert 2*4+2*3+2<19 and 240 in D
    print("available at 126",len(options),"other labels",len(D)-1)
    # Transformed x=2t. Quarter t mod 4, eighth t mod 8.
    for digit_F in (False,True):
        quotas=(7 if digit_F else 5,16 if digit_F else 17,
                7 if digit_F else 5,12 if digit_F else 13)
        even=min(3*max(2+digit_F,4-w)+w for w in range(11))
        assert even==(10 if digit_F else 8)
        lower=[(5 if q==1 else 4)*4 if q%2 else even for q in range(4)]
        print("R0", "F" if digit_F else "60", "quotas", *quotas, "additional cell", *lower)
        assert min(a-b for a,b in zip(lower,quotas))==3
    # In transformed coordinates every odd point has x=2t. Quarter t mod 4.
    for i in range(0,M,2):
        if i%6 not in (0,4):continue
        q=i//2%4
        m,target=(420,q^2) if i%6==0 else (280,q)
        assert (i%6,q)!=(0,target)
        assert all((u-i)%gcd(m,24)==0 for u in range(24) if u%6==0 and u//2%4==target)


def compare(note,update):
    core.tables(note)
    bounds=core.revised(note,update)
    cut,tag="555T","111"
    cert=t.certs(cut,t.overrides())[tag]
    code=t.prev.code_for(tag)
    req={common.request(k,code,cut) for k,v in cert if k[0]=="p"}
    jobs={k:core.task(k) for k in req}
    old=core.allowed
    def allowed(m,r,c,u,geometry):
        return old(m,r,c,u,geometry) and (m not in triple or r%2==1)
    def report(rows,weight,gap):
        assert weight>0
        base=gap*10**15//weight
        gains=[]
        for m in triple:
            addresses=range(gcd(m,144))
            assert all(old(m,r,code,None,cut) for r in addresses)
            charge=max(rows[m][r] for r in addresses)
            even=max(rows[m][r] for r in addresses if r%2)
            gains.append((charge-even)*10**15//(weight*core.S))
        print("base",base,"savings",*gains,"lower floor",base+sum(gains))
        assert base+sum(gains)>0
    tests,base=core.check(code,cut,None,cert,bounds,jobs,report=report)
    try:
        core.allowed=allowed
        n,value=core.check(code,cut,None,cert,bounds,jobs)
    finally:
        core.allowed=old
    print("placement",cut,tag,"tests",n,"direct floor",value)
    assert n==tests and value>0


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    counts()
    compare(*map(Path,sys.argv[1:3]))
    print("PASS")
