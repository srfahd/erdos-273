"""T30 with 100 on the digit of 150. Restrict 240 to quarter 3."""
from functools import cache
from pathlib import Path
import gzip,json,sys
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from restrict70W import check as m
from spot240.four import accelerate
core,cut,Q,t=m.core,m.cut,m.Q,m.t
tags=tuple(d+s+e+'9' for d in 'GJ' for s in '38' for e in '024')+(
    'G319','G339','G379','G819','G839','J819','J839','J310','J312','J314')


def code_for(tag):
    assert tag in tags
    digit,s,e,i=tag
    code=m.first.code_for("L30"+i)
    return (*code[:-2],(digit,int(s),int(e)),*code[-2:])


def allowed(n,r,code,u,c):
    digit,s,e=code[-3]
    if n==240:return r%6==0 and r%16==2*e
    if n==352:return r%16==6 if s==3 else r%8!=6
    return m.allowed(n,r,code,u,c)


def position(z,t,j,k,params):
    digit,s,e=params[-3]
    a,b,c=m.first.position(z,t,j,k,params)
    w=200*int(j!=0)
    c+=int(s==3 and t==3)
    r=0
    if z==0 and t%8==e:
        a+=200
        if digit=="G":
            r=40*(1+t%2)
        elif digit=="J":
            r=200*int(j==0)
            w=0
    return a-r,b,c,r,w


@cache
def cell(z,caps,a,b,c,r,w):
    if z:
        H,high,pure,_=m.first.cell(z,caps,a,b,c)
        d,e,f=caps
        U=1-H
        v=Q(200,1000-d)
        T=min(U,2*v)
        B=lambda p:Q(max(0,(b+p)*1000-7*e),7*(1000-e))
        C=lambda p:Q(max(0,(c+p)*1000-11*f),11*(1000-f))
        saving=C(0)*(B(0)*U+(B(1)-B(0))*T)+B(0)*v*(C(1)-C(0))
        return H,high,pure,saving
    assert a in (488,608,648,688,808,848,888,1008),(a,r)
    d,e,f=caps
    assert d<=448
    if a==1008:return Q(800-d,1000-d),(Q(),)*8,Q(),Q(r+8,1000-d)
    H,high,pure,_=m.cell(z,caps,a,b,c,0,w)
    if a>800 and not w:pure*=Q(1000-a,200)
    return H,high,pure,Q(r,1000-d)


def request(k,code,cut):
    _,z,l,u,*rest=k
    digit,s,e=code[-3]
    req=m.prev.request(k,code,cut)
    if z:return "-",req
    if digit=="J" and e in range(u,8,2**(l-1)):
        if l==4 and e==1:return 5,req
        return l,req
    return 0,req


@cache
def price(row):
    how,data=row
    if how=="-":return m.prev.price(data)
    z,(job,flag,delta),extra=data
    assert z==0 and not flag and not delta and extra is None
    shape,caps,order,bands=job
    old=core.mixed[70]
    assert old==(1,0,1,1,0)
    if how==5:
        assert all(m in order for m in (10,30,40,100,150,240,250,270))
        fixed=(10,30,40,100,150,240,250,270)
        perm=fixed+tuple(m for m in order if m not in fixed and m!=70)+(70,)
        rank=shape,caps,perm,((Q(),)*4,)*2
        old=core.mixed.copy()
        rows=[]
        try:
            for depth,w in ((1,9),(2,11)):
                for n,(a,b,c,d,e) in old.items():
                    if n not in fixed:core.mixed[n]=a,b,max(c,depth),d,e
                rows.append((w,core.task(rank)))
        finally:core.mixed.update(old)
        return {n:(sum(w*r[n] for w,r in rows)+19)//20 for n in order}|{70:0}
    if how==4:
        perm=tuple(x for x in order if x!=70)+(70,)
        return core.task((shape,caps,perm,bands))|{70:0}
    total=24
    binary= ((1,4),) if how==0 else ((how,4-2**(how-1)),(how+1,2**(how-1)))
    terms=[]
    try:
        for i,k in binary:
            if k:
                for j,q in ((1,5),(2,1)):
                    core.mixed[70]=(i,j,1,1,0)
                    terms.append((k*q,core.task(job)))
    finally:core.mixed[70]=old
    assert sum(w for w,row in terms)==total
    return {n:(sum(w*row[n] for w,row in terms)+23)//24 for n in order}


def install():
    m.install()
    t.prev.positions=position
    t.prev.cell=cell
    core.allowed=allowed
    core.request=request
    if "--fast" in sys.argv:core.task=accelerate


def source(tag):
    if tag[2] in "024":return "G"+tag[1:]
    if tag in ("G339","G379"):return "G319"
    if tag in ("G839","J819"):return "G819"
    return tag


def weights():
    with gzip.open(here/'weights.gz') as stream:data=json.load(stream)
    assert set(data)=={source(k) for k in tags} and len(data)==12
    return {k:data[source(k)] for k in tags}


def compare(tag,cert,bounds):
    code=code_for(tag)
    tests=[(k,v) for k,v in cert if k[0]=="p"]
    jobs={r:price(r) for r in {request(k,code,cut) for k,v in tests}}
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
