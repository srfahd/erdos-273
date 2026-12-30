"""Check both halves by independent addresses, physical profiles and ranks."""
if __package__:
    from . import check
else:
    import check
from parityCross.audit import run


if __name__=="__main__":
    run(check,{f"{b}-{a}-{k}" for b in ("101","111") for a in ("01","03")
               for k in ("q1","q3","r01")})
