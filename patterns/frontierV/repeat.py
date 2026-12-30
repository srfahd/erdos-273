"""Numerical replay of three finite relaxations, not a proof or a covering system."""
from pathlib import Path
import json
import sys
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")
if sys.argv[1:] not in ([],["--solve"]):
    raise SystemExit("usage: python repeat.py [--solve]")

directory=Path(__file__).resolve().parent
with np.load(directory/"matrix.npz",allow_pickle=False) as data:
    cl,cu,rl,ru,ptr,row,v,x=(data[k] for k in ("cl","cu","rl","ru","start","index","value","x"))
m,n=len(rl),len(cl)
assert len(ru)==m==6698 and len(cu)==n==len(x)==8334
assert len(ptr)==n+1 and ptr[0]==0 and ptr[-1]==len(v)==len(row)
assert (np.diff(ptr)>=0).all() and row.min()>=0 and row.max()<m
assert np.isfinite(v).all() and np.isfinite(x).all()


def check(v,y,expected):
    assert np.isfinite(y).all() and np.isfinite(v).all()
    Ax=np.bincount(row,weights=v*np.repeat(y,np.diff(ptr)),minlength=m)
    violation=max(0,(cl-y).max(),(y-cu).max(),(rl-Ax).max(),(Ax-ru).max())
    assert violation<1e-6 and abs(y[0]-expected)<1e-6
    return violation


print("rows",m,"columns",n,"nonzeros",len(v))


def inspect(v,x,index,expected):
    print("snapshot objective",format(x[0],".8f"),"max residual below 1e-6",check(v,x,expected)<1e-6)
    columns=json.loads((directory/index).read_text())
    for label in sorted(columns,key=columns.get):
        print(label,format(x[columns[label]],".8f"))
    if not sys.argv[1:]:
        return
    import highspy as hi
    lp=hi.Highs()
    lp.setOptionValue("output_flag",False)
    lp.setOptionValue("threads",1)
    lp.setOptionValue("solver","simplex")
    lp.setOptionValue("primal_feasibility_tolerance",1.e-8)
    lp.setOptionValue("dual_feasibility_tolerance",1.e-8)
    costs=np.zeros(n)
    costs[0]=1.
    lp.addRows(m,rl,ru,0,np.zeros(m+1,np.int32),np.empty(0,np.int32),np.empty(0))
    lp.addCols(n,costs,cl,cu,len(v),ptr,row,v)
    assert (lp.getNumRow(),lp.getNumCol(),lp.getNumNz())==(m,n,len(v))
    lp.run()
    assert lp.getModelStatus()==hi.HighsModelStatus.kOptimal
    y=np.asarray(lp.getSolution().col_value)
    assert abs(y[0]-x[0])<1e-6
    print("fresh solve within 1e-6",abs(y[0]-x[0])<1e-6,"max residual below 1e-6",check(v,y,expected)<1e-6)

print("baseline")
inspect(v,x,"columns.json",-0.05131736)
last=x[0]
for tag,count,expected in [("adjusted",16986,-0.05099905),("marked",23720,-0.04879394)]:
    with np.load(directory/(tag+".npz"),allow_pickle=False) as patch:
        ids=patch["positions"]
        vals=patch["coefficients"]
        sol=patch["x"]
    assert ids.shape==vals.shape==(count,) and sol.shape==x.shape
    assert ids[0]>=0 and ids[-1]<len(v) and (np.diff(ids)>0).all()
    assert (vals!=v[ids]).all() and (vals-v[ids]).max()<1e-12
    assert last<sol[0]<0
    last=sol[0]
    adjusted=v.copy()
    adjusted[ids]=vals
    print(tag,"changed entries",count)
    inspect(adjusted,sol,tag+".json",expected)
