"""Independent projections, changing support lengths and physical rank calculations."""
if __package__:
    from . import check,physical
else:
    import check,physical
from joint378.audit import audit


def placement(tag):
    return ({88:(2,0),280:(8,2*int(tag[-1])),112:(2,0)},
            {m:{0,4} for m in (240,336,420,462)})


if __name__=="__main__":
    tags=[f"{ori}-{q}" for ori in ("101","111") for q in (1,3)]
    audit(check,physical.physical,placement,tags,(0,1))
