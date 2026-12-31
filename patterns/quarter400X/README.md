# The quarter of 400 when 88 lies on the half of 60

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates in the eighth calculation](../mark400DKX/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression of 30 and 210 in the progression of 42. Suppose 270 has even residue and 88 lies on the half of 60.

**The classes at 400 and 40 agree modulo 8.**

## Proof

Use [the placement table at 400](../mark400DKX/README.md#conditional-theorem) with transformed coordinates $x=2t$ on the large parity. Since 88 is on the half of 60, the tag is `3XL017r`, with $r=2,4,6$ the eighth of 336. For each of these three tags append the eighth $e$ of 400 and test all six values other than 1 and 5.

Keep [exactly the same address restrictions, physical marks, intersection credit and two clipped prefixes](../mark400DKX/README.md#proof). The eighteen comparisons use new integer weights. Eleven lists are stored directly. To generate the remaining seven, start with the list indexed by swapping 2 and 6 in both $r$ and $e$. On the two large progressions transpose 2 and 6 in the eighth tests and in the weights indexed by eighths for the high bounds. The [verifier](check.py) evaluates every resulting list afresh on its actual placement.

All eighteen margins are positive. Thus $e$ is 1 or 5. Both are in quarter 1, which contains 40.

## Verification

The [integer lists](weights.gz) give 2,817 regional tests per mode. The least margin occurs at `3XL01723` and `3XL01763`, with floors of 79736514 in [fast mode](fast.txt) and 79736515 in [signed mode](signed.txt), in units of $10^{-15}$. The [audit](audit.py) checks [566,496 projected addresses and 49,770 physical cells](audit.txt), both prefixes and the six remaining placements. The [price review](review.py) checks [6,721 prices on 13 distinct clipped tests](review.txt) by direct integration.

Reproduce the [eighth calculation](../mark400DKX/README.md#verification) first. Use the [external inputs and evaluators](../grouped40V/README.md#verification) from this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
