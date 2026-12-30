"""Independent projections, changing support lengths and physical rank calculations."""
if __package__:
    from . import check,physical
else:
    import check,physical
from joint378.audit import audit


def placement(tag):
    return ({88:(8,2*int(tag[4])),112:(2,0),280:(8,0),420:(4,2)},
            {420:{4},240:{0,4},336:{0,4},462:{0,4}})


if __name__=="__main__":
    tags=[f"{ori}-{q}-3" for ori in ("101","111") for q in range(4)]
    tags.remove("101-3-3")
    tags.extend(("101-3-0","101-3-1"))
    audit(check,physical.physical,placement,tags,(0,1,2))
