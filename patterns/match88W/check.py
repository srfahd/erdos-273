"""Exclude the half of 28 for 88, using the eighth of 240 and the half of 396."""
from functools import cache
from pathlib import Path
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from restrict70W import check as m
from spot240.four import accelerate
core,cut,Q,t=m.core,m.cut,m.Q,m.t
price,request=m.price,m.request


def cases():
    for i,es in (("0","0124"),("2","126")):
        for e in es:yield i+e+"9x9"
    for k in "0246":yield "20"+k+"x9"
    for k in "04":yield "03"+k+"x9"
    for b in "o04":yield "032"+b+"9"
    for k in "026":
        yield "23"+k+"o9"
        for b in ("04" if k=="0" else "4"):
            for h in "01":yield "23"+k+b+h


tags=tuple(cases())


def code_for(tag):
    assert tag in tags
    code=m.first.code_for("L0"+tag[0]+tag[2])
    return (*code[:-2],tag,*code[-2:])


def allowed(n,r,code,u,c):
    i,e,k,b,h=code[-3]
    if n==240:return r%6==0 and r%16==2*int(e)
    if n==396 and h!="9":return r%12==4+6*int(h)
    if n==352:
        if b=="o":return r%8!=0
        if b!="x":return r%16==2*int(b)
    return m.allowed(n,r,code,u,c)


def position(z,t,j,k,params):
    tag=params[-3]
    a,b,c=m.first.position(z,t,j,k,params)
    if not z and t%8==int(tag[1]):a+=200
    if str(t)==tag[3]:c+=1
    return a,b,c,int(j!=0)*200


@cache
def cell(z,caps,a,b,c,width):
    if z:return m.first.cell(z,caps,a,b,c)
    assert 448<=a<=1088 and caps[0]<=448
    H,high,pure,_=m.cell(z,caps,min(800,a),b,c,0,width)
    return H,high,pure,Q(max(0,a-1000),1000-caps[0])


def install():
    m.install()
    t.prev.positions=position
    t.prev.cell=cell
    core.allowed=allowed
    if "--fast" in sys.argv:core.task=accelerate


def source(tag):
    i,e,k,b,h=tag
    if e!="3":return i+e
    if i=="2" and b!="o":return i+e+k+h
    return tag


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)=={source(t) for t in tags}
    return {t:data[source(t)] for t in tags}

def compare(tag,cert,bounds):
    code=code_for(tag)
    tests=[(k,v) for k,v in cert if k[0]=="p"]
    req={request(k,code,cut) for k,v in tests}
    jobs={r:price(r) for r in req}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in tests)
    assert len(tests)==count
    credit=saving*10**15//sum(v for k,v in tests)
    return count,val,credit,val+credit


if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base credit margin")
    for tag,cert in weights().items():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
