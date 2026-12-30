"""Check every address, active class, physical comparison and rank."""
if __package__:
    from . import check
else:
    import check
from anchor02.audit import run


if __name__=="__main__":
    tags=[f"z{v}{h}-{q}-99-3-{bits}" for v in range(2) for h in range(v+1) for q in range(4)
          for bits in ("101","111")]
    run(check,tags,True,None,(1,3))
