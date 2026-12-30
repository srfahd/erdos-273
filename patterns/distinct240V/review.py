"""Reprice the two coefficients directly on every test in region 1."""
import sys
import check
from unionR1L import direct

if sys.argv[3:] not in (["--signed"],["--fast"]):raise ValueError("Select an evaluator")
check.install()
tests=split=total=largest=0
for tag,cert in check.weights().items():
    code=check.code_for(tag)
    for k,v in cert:
        if k[:2]!=["p",1]:continue
        req=check.request(k,code,check.cut)
        omit,(z,raw,extra)=req
        assert not omit and z==1
        if any(line[2]!=line[3] for mat in extra for line in mat):split+=1
        literal=direct.direct((*raw,extra))
        charged=check.price(req)
        assert charged.keys()==literal.keys()
        slack=[charged[m]-literal[m] for m in charged]
        assert min(slack)>=0
        largest=max(largest,max(slack))
        total+=len(charged)
        tests+=1
    print(tag,tests,split,total,largest,flush=True)
assert split
print("PASS")
