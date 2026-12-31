"""Check the quarter with the unrestricted address domain at 336."""
if not __debug__:raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from all296DV import audit

if __name__=="__main__":
    assert set(check.cases)=={k for k in check.m.cases if k[0]=="1"}
    audit.check=check
    audit.run(outside=False)
