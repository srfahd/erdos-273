# Restricting 88 and 198 when 420 is in the progression of 30

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the three-quarter hypotheses](../all378/README.md#conditional-theorem). In particular the geometry is `555T`, orientation `101` or `111`, 150 is in the progression $R_0$ of 30, 210 in the progression $R_1$ of 42 and both sets $A,B$ of witnessing quarters have size three.

**If 420 lies in $R_0$, then 88 lies in quarter 3 and 198 lies in a different third of $R_1$ from 126.**

## Proof

Use [the opposite halves result](../other420/README.md), so 420 lies in the half of 28 and 88 is in quarter 1 or 3. The pair of sets `012` is [already excluded](../right420/README.md). For the other nine representatives per orientation, use [the same placements, shifts and lengths](../thirds420/README.md#proof) with the following changes.

* Put 420 in region 0 on half 0, at transformed residue 0 modulo 12. Count its mark at 7 there. The new mark count is
```math
n=1+z[q\bmod4\in B]+[z=0][q\text{ even}].
```
* Test quarter $r=1$ of 88 with $i=3$, omitting the physical column of 198. Test quarter $r=3$ of 88 with $i=0$, so 198 is in the third of 126. The third digit of the tag is always zero, specifying the half of 420.
* For $r=3$ in `111` in the two pairs `023/012` and `023/013` split according to the half $w$ and third $t$ of 396. Take $w=0,1$ and $t=0,1$ because 126 and 198 are in the same third. Set $w=t=8$ elsewhere to ignore the physical column of 396. The mixed prices retain the region and the half when specified, and the region alone otherwise.

Use [the ordinary joint comparison](../joint378/README.md#joint-bound). At most two marks at 7 occur in either region, so $7b+n\le6$. No restrictions on digits at 5 or 7 are imposed. The 42 positive margins exclude quarter 1 and exclude coincident thirds in quarter 3.

## Verification

The [verifier](check.py) reads [integer weights](weights.gz) using the [shared list of orders](../allThree/README.md#verification). It uses 4,353 regional tests. The smallest final floors in units of $10^{-15}$ are 137244428 in [fast](fast.txt) and 137244429 in [signed](signed.txt) arithmetic for `111-013-012-30088`. The [rank audit](audit.txt) enumerates 720 positions before symmetry. The [physical audit](physical.txt) checks all nine possible positions of 378 on the same grid as 126, 198 and 396. Use the [same inputs and price evaluators](../sixQuarters/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B physical.py | diff -u physical.txt -
~~~
