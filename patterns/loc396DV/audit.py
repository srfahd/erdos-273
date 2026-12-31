"""Audit of the sole change to the domain and of the inherited cell tests."""
from math import gcd
if not __debug__:raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from restore112DV import audit


if __name__=="__main__":
    # Keep the independent chamber and coefficient checks. Test the changed
    # address domain directly for every label, with literal physical residues.
    check.install()
    labels=set(check.core.mixed)|set(check.core.domain(check.cut)[0][1])
    assert len(labels)==544 and 396 in labels
    count=0
    for tag in check.tags:
        code=check.m.code_for(tag)
        for n in labels:
            d=gcd(n,144)
            for x in range(d):
                expected=check.prev.allowed(n,x,code,None,check.cut)
                if n==396:
                    assert expected and d==36
                    expected=not any(y%2==0 and y%3==1 for y in range(x,396,d))
                assert check.allowed(n,x,code,None,check.cut)==expected
                count+=1
    print("changed domain checks",count)
    audit.check.shapes=check.shapes
    audit.check.weights=check.weights
    audit.run()
