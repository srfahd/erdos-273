# The digit of 270 in the progression of 30

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates for the five compulsory placements](../small250V/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42 modulo 6. Suppose 250 has even residue or is absent.

**If 270 lies in $R_0$, its residue differs from that of 60 modulo 5.** Consequently D in the earlier classification can use only the digit of 40. This argument leaves F untreated.

## Four comparisons

Suppose instead that the two residues agree. Use the [five placements](../small250V/README.md#conditional-theorem) and the [comparison with 330 marked in region 1](../markSmall60V/README.md#the-additional-event-in-region-1) with its initial address sets. In particular 280 and 420 have odd original residues. We need neither the subsequent support table nor the separation of 112 and 336. Transporting the even quarters and their eighths as in that comparison gives four pairs for the quarter of 88 and the eighth of 112, namely $(0,0),(0,2),(1,0),(3,0)$.

Take the [four weight lists](../markSmall60V/weights.gz) for `0DS0`, `0DS2`, `1DS0` and `3DS0`. Use the [counts for case 6](../even420V/README.md#physical-comparison) on the ninth of 270 in $R_0$. Here 60 covers 270 on **both** quarters 1 and 3. Thus quarter 1 retains the same length after deletion as in D, 880 thousandths, and uses exactly the [same clipping](../small280V/README.md#clipping-on-quarter-1-of-region-0). In quarter 3 reduce 880 to 680 thousandths. Both quarters already omit the mark of 70. There is no change on other ninths or in other regions.

On these two parts of the ninth write $a$ for the reduced length in thousandths and $d$ for the cap at 5 in the same units. Keep the nominal list, including 270, in the mixed prefixes. Apply the singleton credit

```math
\frac{(a+200-d)_+-(a-d)_+}{1000-d}
```

once and recompute the high and pure terms with the reduced length. This also covers a cap larger than 680. Use the original orders, placements and prices on the two small regions.

All four comparisons are positive. Their least normalized floor in units of $10^{-15}$ is **56766419879** in both [fast](fast.txt) and [signed](signed.txt) arithmetic. This proves the assertion.

## Verification

The [verifier](check.py) uses 488 regional tests. The [audit](audit.py) checks [125,888 projected residues and 11,214 physical cells](audit.txt) with multiplicity. On each of the four physical grids exactly four of the $2\cdot16\cdot9$ entries change. The 14 clipped requests and their coefficients agree with those of the original D comparisons.

Use [the external inputs and evaluators](../grouped40V/README.md#verification) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
~~~
