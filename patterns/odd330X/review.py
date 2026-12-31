"""Check the clipped prices independently."""
if not __debug__:raise RuntimeError('Assertions required')
if __package__:
    from . import check
else:
    import check
from small280V import review

if __name__=='__main__':
    review.m=check
    review.run()
