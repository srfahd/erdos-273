"""Check every address, active class, physical comparison and rank."""
if __package__:
    from . import check
else:
    import check
from anchor02.audit import run


if __name__=="__main__":
    run(check,("q1","q3","r01"))
