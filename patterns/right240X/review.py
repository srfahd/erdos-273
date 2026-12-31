"""Reintegrate all distinct clipped and two-union price vectors."""
if not __debug__:raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from end0BCDV import review

if __name__=="__main__":
    review.check=check
    original=review.combines
    review.combines=lambda tag,z,l,u:original(tag[:8],z,l,u)
    review.run()
