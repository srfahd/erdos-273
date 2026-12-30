"""Direct integration of the clipped mixed prices."""
if __package__:
    from . import check
else:
    import check
from markSmall60V import review

if __name__=="__main__":
    review.m=check
    review.run()
