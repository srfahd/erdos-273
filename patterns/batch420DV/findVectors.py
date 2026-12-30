"""Choose one common projected address per label for three fixed lists."""
from fractions import Fraction as Q
from math import gcd
from pathlib import Path
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
if __package__:
    from . import export as model
else:
    import export as model
m=model.m
joint="quarter280-eighth336/420/462"
where=Path(__file__).resolve().parent


def search(tag,rows,certs,bounds):
    def score(name):
        return max(row["base"]+row["gain"][joint][name] for row in rows)
    name=min(rows[0]["gain"][joint],key=lambda t:(score(t),t))
    a,r,h=name.split("/")
    q,i=map(int,a)
    code=m.code_for(tag)
    local=(*code[:14],(q,i,int(r),int(h)),*code[14:])
    bind={280:(8,2*q),336:(16,2*i),420:(12,int(r)),462:(6,int(h)),
          126:(9,1),270:(9,dict(B=1,C=4,D=0,F=0)[tag[1]])}

    def allowed(n,r,code,u,c):
        if not model.base.allowed(n,r,code,u,c):return False
        if n%6==0 and r%6 in (1,2):return False
        return n not in bind or r%bind[n][0]==bind[n][1]

    m.core.allowed=allowed
    gaps=[]
    losses=[]
    for cert in certs:
        tests=[(k,v) for k,v in cert if k[0]=="p"]
        jobs={r:m.price(r) for r in {m.request(k,local,m.cut) for k,v in tests}}
        correction=sum(v*m.t.envelope(z,l,u,(d,e,f),local)[3]
                       for (_,z,l,u,d,e,f,order),v in tests)
        def report(prices,w,gap):
            gaps.append((gap+correction)/w)
            loss={}
            for n,f in sorted(prices.items()):
                pool={r:f[r] for r in range(gcd(n,144)) if allowed(n,r,local,None,m.cut)}
                M=max(pool.values())
                loss[n]={r:Q(M-x,w*m.core.S) for r,x in pool.items()}
            losses.append(loss)
        m.core.check(local,m.cut,None,cert,bounds,jobs,report=report)
    # Minimize the sum of the three exact normalized price losses
    # independently at each label. Break all ties by the least address.
    result={}
    for n in losses[0]:
        assert all(row[n].keys()==losses[0][n].keys() for row in losses)
        total=lambda r:sum(row[n][r] for row in losses)
        result[n]=min(losses[0][n],key=lambda r:(total(r),r))
    for gap,row in zip(gaps,losses,strict=True):
        assert gap+sum(row[n][r] for n,r in result.items())<0
    return result


def main():
    assert sys.argv[3:]==["--signed"]
    bounds,original,extra=model.base.setup()
    m.six.positions=model.position
    m.six.cell=model.cell
    cuts=json.loads((where/"cuts.json").read_text())
    labels=sorted(set(m.core.mixed)|set(m.core.domain(m.cut)[0][1]))
    data={"labels":labels,"vectors":{}}
    for tag in model.first.tags:
        key=tag.replace("C","B")
        certs=original[tag],extra["p"][key],extra["q"][key]
        assignment=search(tag,cuts[tag],certs,bounds)
        assert sorted(assignment)==labels
        data["vectors"][tag]=[assignment[n] for n in labels]
    print(json.dumps(data,separators=(",",":")))


if __name__=="__main__":
    main()
