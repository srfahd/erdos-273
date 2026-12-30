"""Independent clipped price integration from the parity test at 280."""
if __package__:
    from . import check
else:
    import check
from small280V import review

if __name__=="__main__":
    review.m=check
    review.run()
