"""Recompute both clipped price lists by explicit integration."""
if not __debug__:raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from supportDKX import review


if __name__=="__main__":
    review.check=check
    review.run()
