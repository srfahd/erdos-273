"""Repeat the literal integration on the two cuts at 70."""
if not __debug__:raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from narrow240W import review

if __name__=="__main__":
    review.check=check
    review.run()
