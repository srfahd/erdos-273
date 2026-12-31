"""Direct integration for the modified orders on clipped tests."""
if __package__:
    from . import check
else:
    import check
from small280V import review

if __name__=="__main__":
    review.m=check
    review.run()
