"""Reuse the independent calculations of lift400W for the remaining ten placements."""
if __package__:
    from . import check
else:
    import check
from lift400W import review


if __name__=="__main__":
    review.run(check)
