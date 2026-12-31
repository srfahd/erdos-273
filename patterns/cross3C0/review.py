"""Direct integration of clipped prices and support checks at 70."""
if not __debug__:raise RuntimeError('Assertions required')
if __package__:
    from . import check
else:
    import check
from cross3C.review import run

if __name__=="__main__":run(check)
