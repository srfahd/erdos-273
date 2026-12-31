"""Direct integration of the clipped prices at quarter 1 of region 0."""
if not __debug__:raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from markSmall60V import review

if __name__=="__main__":
    review.m=check
    review.run()
