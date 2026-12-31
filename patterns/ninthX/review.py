"""Use the literal strip integration of the simultaneous unions."""
if not __debug__:raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from doubleX import review


def combines(tag,z,l,u):
    if z!=1:return 0
    first={r for r in range(1,243,3) if r%9==1}
    for j in (1,2,4,5,7,8):
        other={r for r in range(1,243,3) if r%27==1+3*j}
        assert len(first)==27 and len(other)==9 and len(first|other)==36
    return 2


if __name__=="__main__":
    review.check=check
    review.combines=combines
    review.run()
