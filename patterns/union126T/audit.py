"""Audit the union of a third and a disjoint ninth."""
if __package__:
    from . import check
else:
    import check
from union198T.audit import run
if __name__=="__main__":
    run(check,7)
