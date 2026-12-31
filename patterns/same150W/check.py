"""Parity and placement tests when 70 and 210 have the digit of 150."""
from pathlib import Path
from functools import cache
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from grouped40V import check as m
from n5V.check import virtual
Q,t,core,cut,six=m.Q,m.t,m.core,m.cut,m.six

def code_for(tag):
    return (*m.prev.code_for("101")[:-1],tag,"101")

def allowed(n,r,code,u,c):
    tag=code[-2]
    suffix=tag[2:].split('_')[0]
    if '_' in tag:
        if n in (378,330,336):return r%6==4
        if n in (112,240):return r%2==0
    if n==250:return r%2==int(tag[1]!='X')
    if n==270 and tag[1]=='D':return r%2==1
    if n in (112,240) and suffix==str(n):return r%2==1
    if n in (198,330,336,378) and suffix==str(n):return r%6!=4
    if n==270 and tag[1]=='V':return True
    return m.allowed(n,r,(*code[:-2],tag[:2],code[-1]),u,c)

def position(z,t,j,k,params):
    tag=params[-2];q,path=tag[:2];params=(tag[:2],*params[1:])
    a,b,c,_=m.position(z,t,j,k,params)
    if path=='X':a+=8
    if '_' in tag:
        k=int(tag[-1])
        return a,b+int(z and j==k),c,z
    return a,b,c,0

@cache
def cell(z,caps,a,b,c,mark):
    d,e,f=caps
    assert 7*(1000-e)>=2000
    if z:return m.ordinary(z,caps,a,b,c,0,mark)
    assert a>=d
    v,r,w=(Q(1000,p*(1000-cap)) for p,cap in zip((5,7,11),caps))
    M=Q(1000-a,1000-d)
    U=max(M,v)
    V=min(Q(1),r*(7-b))
    W=min(Q(1),w*(11-c))
    Y=min(V,r*(6-b))
    target=v*4/5
    def high(i,j,k):
        if i:xy=Q(1) if j else (V-r)/(1-r)
        elif j:xy=(U-v)/(1-v)
        else:
            q=(U-v-target)*(V-r)+target*(Y-r)
            xy=max(Q(),q)/((1-v)*(1-r))
        return xy if k else xy*(W-w)/(1-w)
    pure=((M-min(M,target))*V+min(M,target)*Y)*W
    credit=(1-W)*(U*(1-V)+target*(V-Y))
    return 1-U,tuple(high(*bits) for bits in six.bits3),pure,credit

def request(k,code,cut):
    _,z,l,u,*rest=k
    job,strip,delta=m.prev.x.request(k,code,cut)
    assert not strip and not delta
    return z,job

@cache
def price(req):
    z,job=req
    base=m.price((z,(1,),job))
    if z:return base
    other=virtual(job)
    return {m:(3*base[m]+other[m]+3)//4 for m in base}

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


tags=(tuple(q+"D" for q in "013")+
      tuple(q+h+str(n) for q in "013" for h in "XV"
            for n in (112,240,330,336,378,198) if n!=198 or q!="0")+
      tuple("0"+h+"198_"+j for h in "XV" for j in "01"))
assert len(tags)==41


def weights():
    with gzip.open(here/'weights.gz') as stream:data=json.load(stream)
    assert set(data)=={k.split("_")[0] for k in tags}
    return {k:data[k.split("_")[0]] for k in tags}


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
