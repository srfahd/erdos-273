# The half of 112 with 270 by 42 and common digit F

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and placements of the comparison at 88](../evenRightFV/README.md#conditional-theorem). Thus in word `0100100`, geometry `555T` and orientation `111`, the class at 150 lies in the progression $R_0$ of 30, the classes at 210 and 270 lie in the progression $R_1$ of 42, and 70, 100, 150 and 210 all have digit $F$ modulo 5.

**The class at 112 occurs, has a private point and agrees with 28 modulo 4.** The proof does not specify the digit of 250.

## Comparison

By [the parity comparison](../right250FV/README.md), 250 occurs with odd residue. By [the quarter comparison](../evenRightFV/README.md), 88 is in quarter 3. Suppose 112 is absent or differs from 28 modulo 4. In transformed coordinates this permits any residue outside zero modulo 4, including every small address. Give 112 a nominal small address if absent.

Apply [the same comparison in region 1](../right250FV/README.md#lengths-and-charges) using quarter $q=3$, $P=L=8$, $N=0$ and no deleted length. This means counting 250 as a singleton on both large regions regardless of its digit. Ignore any extra saving it might allow on a marked digit. The two suffixes B and C cover all possible thirds of 270 relative to 126. Use no physical contribution from 112. Its mixed charge is maximized over all allowed residues, including the two quarters in the half of 100.

Both comparisons are positive. Thus 112 occurs in the required half. Deleting a redundant 112 would preserve the hypotheses and contradict this conclusion, which proves privacy.

## Verification

The [verifier](check.py) uses one [integer list](weights.gz) twice, recomputing the profiles and prices for each choice of ninth. There are 212 tests with multiplicity. The smallest normalized floors occur in `3OB` and are 33992613352 in [fast mode](fast.txt) and 33992613354 in [signed mode](signed.txt), in units of $10^{-15}$. The [physical audit](audit.py) checks the [address projections and physical cells](audit.txt). The [separate integration](review.py) checks [69,278 prices](review.txt) with multiplicity. There are 588 differences by one unit upwards.

Use [the external files and evaluators](../grouped40V/README.md#verification) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
