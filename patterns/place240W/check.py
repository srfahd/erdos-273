"""Restrict 240 in orientation 101 for distinct digits of 70 and 210."""
from pathlib import Path
from copy import copy
from functools import cache
from math import ceil
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from rightDistinctW import check as base
from spot240.four import split
Q,t,x,core,cut,cell=base.Q,base.t,base.x,base.core,base.cut,base.cell
prev=base.prev


def code_for(tag):
    q,i,e=tag
    code=base.code_for('L'+q+i+'9')
    return (*code[:-2],int(e),*code[-2:])


def allowed(m,r,code,u,c):
    if m==600:return True
    if m==352 and code[-1][-1]=="3" and code[-3]==1:return r%8!=6
    if m==240:
        e=code[-3]
        return r%6==4 and (r%4==0 if e==8 else e==9 or r%16==2*e)
    return base.allowed(m,r,code,u,c)


def position(z,t,j,k,params):
    a,b,c=base.position(z,t,j,k,params)
    return a+200*int(z and t%8==params[-3]),b,c


def fast_union(shape, caps, first, plus, plain):
    # The order starts with the compulsory event. Move 5-free labels
    # to the front for each rank-zero correction.
    base = split(shape)
    virtual = copy(base)
    virtual.labels = base.labels | {210: (1, 1, 0, 1, 0)}
    delta = dict(zip(core.P, caps))
    prices = virtual.prices(None, delta, 0, first)
    with_event = sorted(first, key=lambda m: m != 210 and m % 5 == 0)
    without = sorted(first, key=lambda m: m % 5 == 0)
    for row in (0, 1):
        for j in range(4):
            subtract = plus[row][j]
            add = plain[row][j]
            if subtract:
                fees = virtual.prices((row, j), delta, 0, with_event)
                for m in first:
                    if m == 210 or m % 5:
                        prices[m] -= int(subtract * max(0, fees[m] - 1))
            if add:
                fees = base.prices((row, j), delta, 0, without)
                for m in first:
                    if m % 5:
                        prices[m] += ceil(add * fees[m])
    prices[70] = 0
    assert min(prices.values()) >= 0
    return prices


def install():
    base.install()
    core.allowed=allowed
    t.prev.positions=position
    prev.strips=strips
    x.fast_union=fast_union


def compare(tag,cert,bounds):
    code=code_for(tag)
    req={prev.request(k,code,cut) for k,v in cert if k[0]=='p'}
    jobs={r:prev.price(r) for r in req}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    print(tag,count,val,flush=True)
    return val


@cache
def strips(l,u,caps,code):
    v = Q(200,1000-caps[0])
    rows = []
    for j in range(9):
        row = []
        for q in range(u,8,2**(l-1)):
            U = 1-cell(1,caps,*position(1,q,j,0,code))[0]
            T = min(U,2*v)
            assert v<=T<=U
            row.append((1-T,U-T))
        rows.append(row)
    def matrix(k):
        columns=[]
        for a in range(1,5):
            r = [core.band(sorted((v[k] for v in row),reverse=bool(k)),a) for row in rows]
            r.sort(reverse=bool(k))
            assert r[0]==r[2]
            columns.append((r[0],sum(r[3:],Q())/6))
        return prev.prev.correct(tuple(zip(*columns)),l)
    return matrix(0),matrix(1)


tags=tuple(qi+e for qi in ("00","02","10","30") for e in ("01324" if qi=="30" else "138"))


def weights():
    with gzip.open(here/'weights.gz') as stream:data=json.load(stream)
    assert set(data)==set(tags) and len(tags)==14
    return {t:data[t] for t in tags}


if __name__=="__main__":
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    assert sys.argv[3:] in (["--signed"],["--fast"])
    print("case tests margin")
    for tag,cert in weights().items():
        val=compare(tag,cert,bounds)
        assert val>0
