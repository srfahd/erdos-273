"""One comparison with unrestricted deletion of absent prices."""
from pathlib import Path
from math import gcd
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from all180V import check as source
from reserve150V.audit import S

core=source.core
cut,tag="555T","111"
code=source.prev.code_for(tag)
labels=sorted(S)


def allowed(m,r,code,u,c):
    if m==150:return r%6==0
    if m in (126,210):return r%6==4
    return source.prev.allowed(m,r,code,u,c)


def install():
    core.allowed=allowed
    # Restore the ordinary single-mark request. In particular 180
    # participates with its full price at the position in the order.
    core.request=source.legacy


def cert():
    return source.overrides()[cut+"-"+tag]


def calculate(bounds):
    install()
    data=cert()
    req={core.request(k,code,cut) for k,v in data if k[0]=="p"}
    assert all(not strip and not delta for _,strip,delta in req)
    jobs={r:core.task(r[0]) for r in req}
    reports=[]
    tests,base=core.check(code,cut,None,data,bounds,jobs,
                          report=lambda *args:reports.append(args))
    (prices,weight,gap),=reports
    assert weight>0 and base==gap*10**15//weight
    assert len(labels)==17 and set(labels)<=set(core.mixed)
    values=[]
    for m in labels:
        # All 17 have unrestricted supports, so this is precisely
        # their contribution to the cost, before dividing by core.S.
        assert all(allowed(m,r,code,None,cut) for r in range(gcd(m,144)))
        fee=max(prices[m][r] for r in range(gcd(m,144)))
        assert fee>=0
        values.append((fee*10**15//(core.S*weight),m))
    return tests,base,sorted(values)


def run(bounds):
    tests,base,fees=calculate(bounds)
    print(cut,tag,"regional tests",tests,"base",base)
    print("modulus charge")
    for fee,m in fees:print(m,fee)
    gain=sum(fee for fee,m in fees[:9])
    print("nine smallest",gain,"lower bound",base+gain)
    assert base+gain>0
    print("PASS")


if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    run(core.revised(note,update))
