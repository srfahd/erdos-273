"""Recompute both mixed price integrals with literal cut points."""
if __package__:
    from . import check
else:
    import check
from end420KW import review


if __name__=="__main__":
    review.run(check)
