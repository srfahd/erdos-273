"""Check every address, active class, physical comparison and rank."""
if __package__:
    from . import check
else:
    import check
from cross600.audit import run


if __name__=="__main__":
    tags=[f"{bits}-{a}-{i}-{v}{h}-{q}-{d}" for bits in ("101","111")
          for a in ("01","03") for i in (0,2) for v in range(2) for h in range(v+1)
          for q in range(4) for d in ((0,1) if bits=="111" and a=="03" and v==h==0 and q==3 else (3,))]
    run(check,tags)
