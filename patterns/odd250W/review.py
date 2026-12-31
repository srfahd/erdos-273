"""Apply the strip verification of gap150W to the present price requests."""
if __package__:
    from . import check
else:
    import check
from gap150W import review


if __name__=="__main__":
    original=review.check
    try:
        review.check=check
        review.main()
    finally:
        review.check=original
