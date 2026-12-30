"""Independent clipped price checks on all three sets of lists."""
from itertools import chain
if not __debug__:
    raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from markSmall60V import review

if __name__=="__main__":
    review.m=check.m
    check.m.weights=lambda:chain.from_iterable(check.weights(s) for s in check.shapes)
    review.run()
