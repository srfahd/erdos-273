"""Count all placements before the binary normalization and check every physical term."""
from itertools import product
if not __debug__:raise RuntimeError('Assertions required')
if __package__:
    from . import check
else:
    import check
from cross3C import audit as previous
from cross3C.audit import orbit,stats


def placements(cases):
    groups={(tag[:8],tag[-1]) for tag in cases}
    for prefix,w in groups:
        assert prefix=='3CL02021'
        digits=tuple(product('DSF','DSF'))
        def matches(mark,t):
            x,y=t
            if mark=='T':return x=='S'
            if mark=='G':return x=='F'
            if mark in 'SF':return y==mark
            if mark=='E':return x==y=='D'
            if mark=='P':return y=='F'
            if mark=='K':return y=='D'
            assert mark=='U'
            return True
        slots=tuple(product((0,2),range(0,8,2),range(3,16,4),range(8),range(8)))
        seen=set()
        for tag in cases:
            if tag[:8]!=prefix or tag[-1]!=w:continue
            previous.check.code_for(tag)
            assert all(t=='9' or int(t) in domain for t,domain in zip(tag[8:13],
                       ((0,2),range(0,8,2),(3,7),range(8),range(8))))
            active=[t for t in digits if matches(tag[-2],t)]
            assert active
            for values in slots:
                if all(t=='9' or v==int(t) for v,t in zip(values,tag[8:13])):
                    seen.update(product(orbit(*values),active))
        target={(slot,t) for slot,t in product(slots,digits)
                if not (slot[-1]%2 and t[1]=='S')
                and not (slot[-1]%4==1 and t[1]=='D')}
        assert w=='0'
        residual={(slot,t) for slot,t in target if slot[1] in (2,4,6) and slot[3]%4==1
                  and slot[4]%4==3 and slot[4]!=slot[2]%8 and t==('D','D')}
        assert target-seen==residual and len(residual)==48
        stats['pending']+=len(residual)
        target-=residual
        assert target<=seen,(prefix,w,len(target-seen),next(iter(target-seen),None))
        stats['placements']+=len(target)


if __name__=="__main__":
    previous.placements=placements
    previous.run(check)
