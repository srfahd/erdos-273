# Excluding both positions of 270 in the progression of 42 with 88 in quarter 3

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates used to locate 180](../leftDV/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. Suppose 250 has even residue or is absent.

**The normalized tags `3BS0` and `3CS0` are impossible.** Thus when 88 occupies quarter 3, 270 cannot lie in $R_1$.

## Proof

Normalize 112 to eighth 0 and retain all [39 restrictions](../markSmall60V/support.txt). Use [198 and 462 in the progression of 42](../bothDV/README.md) and [180 on the half of 28 in the progression of 30](../leftDV/README.md). In $R_1$ take the third of 126 to be 0 and the ninth of 270 to be 0 in B or 1 in C. These cases distinguish whether 270 is on or off the third of 126. Use [the normalization for 180](../end0BF/README.md#eight-comparisons) in $R_0$. Independently of these choices in $R_1$, take the third of 180 to be 0, transporting the descendants in $R_0$ along with it. No other physical placement in this region uses a finer ternary digit.

Take every triple of the quarter $q$ of 280, the eighth $i$ of 336 and the transformed address $r$ of 420 modulo 12 in

```math
(q,i,r)\in\{0,2\}\times\{2,4,6\}\times\{0,4,10\}.
```

Here [112 and 336 occupy distinct eighths](../same112DV/README.md). Bind the prices to these choices as in [the joint comparison](../batch420DV/README.md#proof). In both large regions mark 280 and 420 at 7 where active. In $R_1$ count 336 at 7 on its eighth. In $R_0$ count 180 at 5 on its half and third. There the individual length at 5 on the half of 28 is 440 thousandths, increased to 640 on this third. The opposite half retains the [clipping on quarter 1](../small280V/README.md#clipping-on-quarter-1-of-region-0). There is no singleton credit.

In $R_1$ count 198 at 11 on its third. Use the rectangle of 462 and the [mixed intersection saving for 70, 210 and 330](../end3FS0/README.md#a-mixed-intersection-saving-in-region-1). The individual length at 5 is at most 640 thousandths, $b+2\le6$ and $c+1\le10$ in the notation of that comparison. As in [the envelope for 198](../leftDV/README.md#comparisons), take the componentwise maximum of the high and pure coefficients and minimum integrated saving over all three thirds of 198, with identical mixed bands. In C the two thirds off the third of 126 are both evaluated.

Each triple uses one of [18 integer lists](weights.gz). For each list recompute all coefficients in both B and C. Add the weighted mixed intersection credit rounded down separately. A covering would require a nonpositive result. All 36 results are positive. Their minima in units of $10^{-15}$ are **1702310849** in [fast mode](fast.txt) and **1702310850** in [signed mode](signed.txt), at `3CS0` with $(q,i,r)=(0,2,0)$.

## Verification

The [verifier](check.py) uses 3,840 regional tests with multiplicity. The [audit](audit.py) reconstructs the [1,132,992 projected address checks and 149,868 physical cell checks](audit.txt), including 72 clipped tests. It checks all three concrete choices beneath the envelope in each test of region 1.

Use [the external inputs and evaluators](../grouped40V/README.md#verification) from this directory after verifying the preceding placement results.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --fast | diff -u audit.txt -
~~~
