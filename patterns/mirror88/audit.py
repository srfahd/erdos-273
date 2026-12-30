"""Check the location split, addresses, supports, marks and sorted prices."""
if __package__:
    from . import check
else:
    import check
from mirror02.audit import run


if __name__=="__main__":
    # Quarters 0 and 2 can be interchanged. When 88 is on 3 the same
    # interchange puts 280 at 0 without moving 88.
    positions=set()
    for m in (462,600):
        for r in range(4):
            for q in (0,2):
                flip=r==2 or m==600 and r==3 and q==2
                t=(r^2) if flip and r%2==0 else r
                if m==600 and t==3:assert (q^2 if flip else q)==0
                positions.add(f"{m}-{t}")
    assert len(positions)==6
    run(check,sorted(positions))
