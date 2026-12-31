"""The first set of witnesses omits quarter zero or three."""
from pathlib import Path
from functools import cache
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from grouped40V import check as m
Q,t,core,cut,six=m.Q,m.t,m.core,m.cut,m.six

def code_for(tag):
    return (*m.prev.code_for("101")[:-1],tag,"101")

def allowed(n,r,code,u,c):
    if n==270:
        mode=code[-2][1]
        if mode=="V":return True
    if code[-2][1]=="V" and n==250:return r%2==1
    return m.allowed(n,r,(*code[:-2],code[-2][:2],code[-1]),u,c)

def position(z,t,j,k,params):
    a,b,c,_=m.position(z,t,j,k,(params[-2][:2],params[-1]))
    if z==0 and t%4==int(params[-2][-1]):return a-40,b,c,0
    return a,b,c,t%2

@cache
def cell(z,caps,a,b,c,k):
    d,e,f=caps
    assert 7*(1000-e)>=2000 and a<=680
    v,r,w=(Q(1000,p*(1000-cap)) for p,cap in zip((5,7,11),caps))
    M=min(Q(1),Q(1000-a,1000-d))
    U=max(M,v)
    V=min(Q(1),r*(7-b))
    W=min(Q(1),w*(11-c))
    Y=min(V,r*(6-b-z))
    first=Q(200-min(160,max(0,d-a)),1000-d)
    shrink=min(first-v/5,k*v/5)
    target=first-shrink
    def high(i,j,k):
        if i:xy=Q(1) if j else (V-r)/(1-r)
        elif j:xy=(U-v)/(1-v)
        else:
            q=(U-v-target)*(V-r)+target*(Y-r)
            xy=max(Q(),q)/((1-v)*(1-r))
        return xy if k else xy*(W-w)/(1-w)
    pure=((U-target)*V+target*Y)*W
    credit=(1-W)*(U*(1-V)+first*(V-Y))+W*shrink*(V-Y)
    return 1-U,tuple(high(*bits) for bits in six.bits3),pure,credit

def request(k,code,cut):
    _,z,l,u,*rest=k
    job,strip,delta=m.prev.x.request(k,code,cut)
    assert not strip and not delta
    if z==0:
        if l==1:return z,(1,2),job
        if l==2 and u==int(code[-2][-1])%2:return z,(3,),job
        if l>=3 and u%4==int(code[-2][-1]):
            assert job[2][-1]==150
            return z,(),job
    return z,(1,),job

@cache
def price(req):
    z,depths,job=req
    if z!=0:return m.price((z,(1,),job))
    if not depths:return core.task(job)|{150:0}
    out=[]
    original=core.mixed[150]
    assert original==(1,1,2,0,0)
    try:
        for dep in depths:
            core.mixed[150]=(dep,*original[1:])
            out.append(core.task(job))
    finally:core.mixed[150]=original
    n=len(out)
    return {i:(sum(v[i] for v in out)+n-1)//n for i in core.mixed}

def install():
    m.install()
    six.positions=position
    six.cell=cell
    core.allowed=allowed
    core.request=request

def compare(tag,cert,bounds):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req={request(k,code,cut) for k,v in keys}
    jobs={r:price(r) for r in req}
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    credit=saving*10**15//sum(v for k,v in keys)
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    return count,val,credit,val+credit


tags=tuple(q+s+j for j in "03" for q in ("0123" if j=="0" else "013") for s in "XBCV")


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)=={k.replace("C","B").replace("V","X") for k in tags}
    return {k:data[k.replace("C","B").replace("V","X")] for k in tags}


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
