"""Mark the eighth of 336 in the 3F case with 112 even."""
from pathlib import Path
import sys
if not __debug__:raise RuntimeError('Enable assertions')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from restore112DV import check as m
core,t,cut=m.core,m.t,m.cut
request,price=m.m.request,m.m.price
cases=tuple('3FL9'+e for e in '0246')


def code_for(tag):
    assert tag in cases
    a=m.m.code_for(tag[:4])
    return (*a[:14],int(tag[4]),*a[14:])


def position(z,t,j,k,params):
    a,b,c,s,omit,large=m.m.position(z,t,j,k,params[1:])
    if z and t%8==params[0]:b+=1
    assert b<=4
    return a,b,c,s,omit,large


def allowed(n,r,code,u,c):
    if n==336:return r%6==4 and r%16==2*code[14]
    return m.allowed(n,r,(*code[:14],*code[15:]),u,c)


def install():
    old=m.install()
    m.restore(old,'S')
    m.six.positions=position
    core.allowed=allowed


def weights():
    cert=dict(m.weights('S'))['3FL9']
    for tag in cases:yield tag,cert


def compare(tag,cert,bounds):
    code=code_for(tag)
    tests=[(k,v) for k,v in cert if k[0]=='p']
    jobs={r:price(r) for r in {request(k,code,cut) for k,v in tests}}
    n,val=core.check(code,cut,None,cert,bounds,jobs)
    weight=sum(v for _,v in tests)
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in tests)
    credit=saving*10**15//weight
    assert n==len(tests) and credit>=0
    return n,val,credit,val+credit


if __name__=='__main__':
    assert sys.argv[3:] in (['--signed'],['--fast'])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print('case tests base credit margin')
    for tag,cert in weights():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
