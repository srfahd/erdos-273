"""Check every address, active class, physical comparison and rank."""
if __package__:
    from . import check
else:
    import check
from anchor02.audit import run


if __name__=="__main__":
    tags=[f"z{v}{h}-{q}-99-{t}" for v in range(2) for h in range(v+1) for q in range(4)
          for t in ((0,1) if (v,h,q)==(0,0,3) else (3,))]
    run(check,tags,True,1)
