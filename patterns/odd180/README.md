# Two disjoint sets of rows for the class at 70

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even. **The orientation `550T-1010Y-ESS` is impossible.**

Write $G$ for the common digit modulo 5 of 70 and 210. Use the [three alternatives for 70](../fine70/short.md#the-even-half-of-60). As in `550D`, the class at 486 removes just one row in region 0. The digit partition does not use 256. The numerical comparisons use the small parity of 256 in `550T`.

* **H0.** On the even half of $q$ and the ninth of 270, the classes at 10, 30, 60 and 270 occupy whole digits. If any two agree modulo 5, or if 150 uses one of those digits, there is overlap of at least $1/25$. The [first certificate](550T-1010Y-ESS-H0.gz) excludes this case by using eight retained rows in that half.
* The digits of 10, 30, 60, 270 and 150 thus exhaust the five possibilities. The [private point of 70 in this half](../more70/README.md) rules out the first three for $G$. **G150.** If 150 has digit $G$, the [second certificate](550T-1010Y-ESS-G150.gz) excludes it using only 150 to shorten the event of 70 on the axis at 5, with weight $1/4$ at depth two for caps up to $448/1000$. Both comparisons leave 180 and 240 unrestricted.
* **G270.** It remains to suppose 270 has digit $G$. The [first comparison](../trials355/README.md#additional-information-from-180-and-240) excludes 180 in region 1. We treat both remaining alternatives `00` and `01`, with 240 outside or inside region 1 respectively. The [previously unsuccessful weights](../trials355/cross/) suffice in all but one comparison below.

## Physical positions

Use [the large regions and labels](../fine70/README.md#conditional-theorem), writing $x=2q$ on the large parity. In `550T` the class at 486 removes one of the 81 ternary rows in region 0. Region 1 retains all 81 rows. In region 0 write $Y$ for the nine rows of 270 before deletion. The letters `ESS` fix 112 at $q=0\bmod8$ and put 352 and 448 on the small parity. The [normalizations and physical lengths](../oct240/README.md) apply as follows.

* `S` puts 180 in either small region. Otherwise `0ht` puts 180 in region 0 in half $h$ of $q$. Its 27 rows form a third $T$. When $t=0$, this third contains $Y$. When $t=1$, the two sets are disjoint. Both unmarked thirds give the same histograms before arbitrary row deletion. Keep the contribution of 180 at 5 on its whole physical support.
* In `011` alone, distinguish the location of 240. A final `S` permits both small regions. A pair `wr` puts 240 in large region $w$ in octant $q=r\bmod8$. Keep its contribution at 5 precisely in that octant of $w$. The [same binary permutation](../oct240/README.md#addresses) reduces the eight possible octants to $0,1,2,3,4$ in either region. It fixes the half of 180.

Throughout use the [shorter price of 70](../fine70/short.md#the-even-half-of-60) in region 0 with weights $45/53$ and $8/53$, except for the refinement below. This price uses the ordinary length of 70 in each eligible binary test, with at most 72 active ternary rows since it can be omitted on $Y$. Changes to the physical lengths of 180 and 240 affect the sorted discount, which multiplies only the part prime to 5. Their locations are also used in the maximum over single addresses. The two refinements are needed only for `00-011-03`.

## The last address

Thus 180 occupies the odd half in region 0, $Y$ and $T$ are disjoint, and 240 occupies octant 3 in region 0. The fourth digit of the branch label `1010` puts 270 in region 0.

**Case D.** Suppose 180 has a different digit from $G$. In quarter $q\equiv1\bmod4$, throughout region 0, the three distinct whole digits of 10, 30 and 40 are active, along with the class of 150 of length $1/25$ at 5. On $Y$ there is a fourth whole digit $G$ from 270. On $T$ there is the whole digit of 180. If 180 repeats any of the first three digits, at least $1/5$ is wasted on $T$. Otherwise the two lists of whole digits together include all five digits, since [the first three differ from G](../full331/README.md#an-additional-discount-off-the-common-digit). Then 150 overlaps a whole digit throughout $Y$ or throughout $T$.

In either case there is a saving of at least $1/25$ in the quarter on at least eight retained rows. The [truncated overlap estimate](../fine70/README.md#two-tests-for-overlap) permits this saving because the compulsory sum is at least $4/5+1/25$. It is actually $888/1000$ in both sets of rows in this quarter, since 240 lies outside it. Thus the ordinary excess correction is zero there. For each region 0 test containing quarter 1 increase the demand per unit weight by

```math
\frac{8\cdot40}{24\cdot81\cdot(1000-i)},\qquad i=1000\delta_5.
```

**Case G.** Suppose 180 also has digit $G$. In region 0 on the odd half of $q$, 70 is unnecessary on all $9+27=36$ rows of $Y$ and $T$ before deletion. Every point of 70 on these rows is already covered by 270 or 180. The singleton measure has zero mass on $G$ there. The high and pure bounds and the mixed discount therefore remain valid.

Use this omission only in region 0 tests entirely inside the odd half. At most 45 rows can need 70. After [binary and ternary compression](../fine70/README.md#when-270-has-digit-g), 70 occupies the first 27 rows and at most 18 of the 53 outer rows. The other indicators in each fixed binary strip are constant on the outer rows. The corrected term prime to 5 ignores 70. The ordinary mixed prices thus enter with weight $18/53$ and the kernel with 70 at ternary depth two with weight $35/53$. As in the original comparison, both kernels use the same order. No overlap saving from case D is used here.

## Verification

The [verifier](confirm.py) checks 1,152 choices before normalization, including both alternatives for the digit of 180. The [replay](replay.txt) uses three new certificates, including [the one in case G](550T-1010Y-ESS-G180.gz), and repeated uses of the two earlier weight vectors. It checks 3,541 regional tests, including 1,189 double events, and 1,143 sets of widths. The smallest normalized margin, scaled by $10^{15}$ and rounded down, is 269,426,997. In case D it adds the extra saving to the exact signed margin before rounding down. The other margins use the common verifier directly.

Use the [two external inputs](../choice389/README.md#replay) and run from this directory.

~~~sh
python3 -Bu confirm.py "$NOTE25" "$UPDATE"
~~~

The flags `--fast --paired` enable the optional accelerators. Add `--cross` to compare each modified kernel with the Python computation.
