"""Direct two-thirds prices and clipping on quarter 1 of region 0."""
if __package__:
    from . import check
else:
    import check
from quarterX import review

if __name__=="__main__":
    review.check=check
    review.run()
