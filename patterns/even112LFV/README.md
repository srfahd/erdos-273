# The half of 112 with 270 by 30 and common digit F

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses of the comparison at 88](../evenLeftFV/README.md#conditional-theorem). Thus in word `0100100`, geometry `555T` and orientation `111`, 150 and 270 lie in the progression $R_0$ of 30, 210 lies in the progression $R_1$ of 42 and 70, 100, 150 and 210 all have a common digit $F$ modulo 5.

**The class at 112 occurs, has a private point and agrees with 28 modulo 4.**

## Proof

By [the comparison at 270](../leftRowFV/README.md), 250 is odd and 270 has the digit of 40. By [the quarter theorem](../evenLeftFV/README.md), 88 is in quarter 3. Suppose 112 is absent or differs from 28 modulo 4. In transformed coordinates use all residues outside zero modulo 4, including every small address. Give 112 a small address if absent.

Apply [the comparison for 270 in region 0](../leftRowFV/README.md#proof) with quarter 3, $P=L=8$ and $N=0$. Count 250 as a singleton in both large regions regardless of its digit. Ignore any extra saving it might allow on a marked digit. Delete 270 in quarter 1 on its ninth. Keep the two endpoint prices at 5 and use no clipping of optional labels. There is no physical contribution from 112. Its mixed charge is maximized over all allowed residues. The resulting margin is positive, proving the placement. Deleting a redundant 112 would preserve the hypotheses and contradict the placement.

## Verification

The [verifier](check.py) uses [one list](weights.gz) with 114 tests. The normalized floors in units of $10^{-15}$ are 34043671925 in [fast mode](fast.txt) and 34043671926 in [signed mode](signed.txt). The [physical audit](audit.py) checks [31,472 projections and 3,348 cells](audit.txt) with multiplicity. A [literal integration](review.py) checks [38,258 prices](review.txt) over 74 requests. It gives 37,957 exact matches and 301 cases of rounding up by one.

Use [the external files and evaluators](../grouped40V/README.md#verification) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
