# A private point at 70 in the region of 30 and 42

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

Adopt the assumptions and coordinates of [the quarter comparison at 70](../quarter70/README.md), for the same twelve pairs. Assume the [whole-region exclusions](../whole389/README.md). If $a_{30}\equiv a_{42}\pmod6$, the class at 70 has **a private point congruent to $a_{30}$ modulo 6**. In particular 70 is disjoint from both 30 and 42.

## Proof

Use [the placement codes](../routes389/README.md). The common region of 30 and 42 is called region 0. Both classes occur, as do the classes at 10, 28, 40 and 70, all with odd residues in the original coordinates. The whole-region exclusions eliminate the 16 words beginning with `003`. Thus 22 has an odd residue too. An absent 22 could have been placed nominally in the excluded parity.

Suppose there is no private point of 70 in region 0. Every integer of this region is then covered without 70. One can omit that label in the comparisons of region 0, keeping it in region 1. This is a restriction on where to charge the label, leaving its actual prime powers and the low-prime comparison unchanged. In particular the [initial interval bound](../rederive339/README.md#compression-and-one-hand-calculation) applies to any sublist with the same order of the 517 mixed labels. The active sublist in region 0 can now omit 70. All other classes remain available on their usual regions, including any redundant ones.

Apply the [whole-region comparison](../routes389/README.md) with the combined table. Compute each price at its actual modulus. Use both regions 0 and 1 for 10, 22, 28 and 40, only region 0 for 30 and 42, and only region 1 for 70. For 88 use either both regions 0 and 1 or both regions 3 and 5. These alternatives exhaust its parity choices and allow absence. Every other destination, including those of 60, 66 and 210, is free. The first calculation uses a single-region flag only in the final placement maximum of 70. The second explicitly lists its one contributing region.

| Original parity of 88 | Tests | Shape records | First floor | Independent floor |
|---|---:|---:|---:|---:|
| [Odd](000...0.gz) | 80 | 169 | 38585469516 | 38585469517 |
| [Even](000...3.gz) | 90 | 161 | 26801106635 | 26801106635 |

The floors use the normalized margin at scale $10^{15}$. Each comparison contradicts coverage. The private point must therefore exist. Either intersection with 30 or 42 would contain the entire lift of 70 to this region, since both least common multiples are 210. This proves disjointness.

## Consequences at 210

**The class at 210 must exist and have a private point.** If it were absent or removable, first dispense with it. Insert the lift of 70 in region 0 as the new class at 210, which is permitted because 211 is prime. All the hypotheses persist and 70 now has no private point in region 0, a contradiction.

**If 70 has no private point in region 1, the residue at 210 lies in region 0.** Indeed, use the lift of 70 in region 0 as the new class at 210. Replace the old 70 by the class at 70 containing the old 210. This still covers all integers. Region 1 needed no old 70, and every point formerly covered there by 210 is covered by the new 70. The omitted third odd progression modulo 6 is covered by 6. The new 210 covers the contribution from 70 in region 0, and the new 70 covers every former contribution from 210 in any parity. If the old 210 lay outside region 0, that region would now be covered without the new 70, contradicting the theorem.

**An implication at 420.** Suppose 70 meets 28, or meets 60 with 60 in region 0. Then 420 must also be present with a private point. The class meeting 70 covers exactly one half modulo 420 of its region 0 lift modulo 210. For 28, the necessary agreement is modulo 14. For 60, agreement modulo 10 and membership in the same region give agreement modulo 30. These are precisely the greatest common divisors with 210. Both least common multiples are 420. If 420 were redundant, first remove it. If it is absent, insert a class there covering the remaining half, which is permitted since 421 is prime. This contradicts the private point in region 0. If both intersections occur with 60 in region 0, the covered halves must be the same and $a_{28}\equiv a_{60}\pmod4$.

## Replay

Set `NOTE25` and `UPDATE` following [the earlier setup](../choice389/README.md#replay). In this directory run

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" --fast
python3 -Bu confirm.py "$NOTE25" "$UPDATE"
~~~

The accelerator in the [first calculation](replay.txt) is optional. The [second calculation](confirm.txt) uses the independent low-prime kernel. With [the search dependencies](../priorities/README.md#replay), the numerical proposals can be regenerated in a new directory.

~~~sh
out=$(mktemp -d)
python3 -Bu search.py "$NOTE25" "$UPDATE" "$out"
~~~

The exploratory search restricts 60 and 210 to the large regions and uses preliminary trials at 66 to choose weights. Neither exact calculation requires any of these restrictions. The proof uses the stored integer weights, independent of the numerical optimizer.
