# An odd class modulo 150 in 0100100

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) and word `0100100`. In the original coordinates write $R_0,R_1$ for the progressions modulo 6 containing the classes at 30 and 42 respectively. **The class at 150 occurs in $R_0$ or $R_1$ and has a private point.** Its digit at 5 differs from that of 10 and, in $R_0$, also from that of 30.

## Comparison

Suppose 150 is absent or even. Allow it either small region, choosing one arbitrarily if its trace on the free grid is empty. By [the placement of 210](../even210/README.md#conditional-theorem), charge 210 in one of the two large regions, maximizing its price over both choices. These are the only two changes to the [earlier comparison](../even210/README.md#physical-lengths). In the transformed coordinates, the possible residues modulo 6 for 150 are $1,3,5$ and those for 210 are $0,4$. Both moduli have greatest common divisor 6 with 144.

Keep the [same individual lengths and single marked event](../even210/README.md#a-single-marked-event), marking 70 alone in both large regions. The additional condition at 7 from 210 does not enter the marked event calculation. The ordinary mixed prices for both 150 and 210 stay in the full order, including their contributions when active. The proof does not require either digit of 210 to agree with the corresponding digit of 70. There is no restriction on the placements of 126, 198, 250, 270, 330, 396 and 420.

The [computation](check.py) uses the [35 geometries](../loss0100/README.md#geometry) and eight orientations in each. For 54 of these comparisons it uses the weights from [the earlier comparison](../even210/check.py) and computes the charges with the new supports. The remaining 226 comparisons use local weights. There are 14,880 regional tests. Both evaluations attain their minimum normalized floors in `331O` at `001`, with 71,944,760 and 71,944,762 respectively at scale $10^{15}$. Each strictly positive margin contradicts the nonpositive bound required of a cover.

Deleting a redundant class at 150 would give the excluded case of absence, with the word unchanged. Hence 150 has a private point. Its odd residue cannot belong to the progression of 6, and it cannot be contained in 10 or 30.

## Agreement with 100

If 100 and 150 agree modulo 25 then 150 covers all points of 100 in its progression modulo 6. The [private point of 100](../even100C/README.md#conditional-theorem) must be in the other progression. Recall that 60 is in $R_0$ in this word.

* If 150 is in $R_1$, then 100 differs from 30 modulo 5 and from 60 modulo 20. Agreement in either case would cover the remaining trace of 100 in $R_0$.
* If 150 is in $R_0$ and agrees with 60 modulo 5, then 100 and 60 agree modulo 4. Opposite halves would cover all points of 150.

## Exchanges

Let $m$ be 150 or 210 and let $n$ be an admissible multiple of $m$ distinct from $m$ and outside the labels defining the frame and the word. If $n$ is absent or even, the private points of $m$ occupy **at least two different residues modulo $n$**. Otherwise replace $n$ by the class containing all private points and use $m$ to cover the former class of $n$, omitting $m$ if $n$ was absent. The old $n$ was disjoint from the old $m$, so the other points of the old $m$ remain covered. This contradicts the necessity of an odd class at $m$. This argument includes $n=750$ for $m=150$.

Consequently, if classes other than $m,n$ cover all but one lift of $m$ modulo $n$, the class at $n$ must be odd and must itself have a private point. Indeed deletion of a redundant $n$ leaves the hypothesis on those other classes unchanged. In the following applications $6$ divides $n$, so that private point lies in $R_0$ or $R_1$.

* **At 420.** If 210 agrees with 28 modulo 7, or if 210 is in $R_0$ and agrees with 60 modulo 5, then 420 is necessary and odd. In either case one of the two lifts of 210 modulo 420 is covered by the indicated class.
* **At 600.** Suppose 150 is in $R_0$ and agrees with both 60 and 40 modulo 5, and that 60 and 40 differ modulo 4. Then 600 is necessary and odd. The four lifts of 150 modulo 600 correspond to the four odd residues modulo 8. Two are covered by 60 and a third by 40. The same conclusion holds if 100 and 150 agree modulo 25, 150 and 40 agree modulo 5 and 100 and 40 differ modulo 4. In this case 100 covers two lifts and 40 a third, in either progression of 150.

## Finding the weights

We first took the tests of the [small-210 comparison](../even210/README.md), keeping their multipliers and estimating the change in the two combined prices. For each of 150 and 210 the weighted price is constant within one region, as its projected address is just a residue modulo 6. This gave 54 candidate transfers. We then used a finite linear program on the other cases, seeding it with the earlier tests and, when available, tests from the same orientation of 555T. We sorted mixed labels by decreasing fractional occupancy on each test region and added violated inequalities with these orders. The dual solution provided integer multipliers after rescaling and rounding. The [verifier](check.py) uses the resulting weights and recomputes every comparison with the new supports, including each transferred case.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [ordinary price evaluators](../more198Z/README.md#replay). In this directory run with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
