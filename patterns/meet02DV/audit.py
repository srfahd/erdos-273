"""Audit the same two thirds with 112 in the other even quarter."""
if not __debug__:raise RuntimeError('Assertions required')
if __package__:
    from . import check
else:
    import check
from meet198DV import audit

if __name__=="__main__":
    assert set(check.cases)=={k for k in check.m.cases if k[3]=='2' and k[4]!=k[6]}
    audit.check=check
    audit.run()
