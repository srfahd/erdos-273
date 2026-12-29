# Necessary addresses in the last even position of 180 on 333T

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In `333T` suppose 40 and 100 differ from 28 modulo 4, 270 lies in the progression $R_1$ of 42 modulo 6, and 180 in the progression $R_0$ of 30 modulo 6. Then the parity string is **ESL**, and the following conditions are necessary in the original coordinates.

* 336 lies in $R_1$ and agrees with 28 modulo 4.
* 750 lies in $R_0$.
* 196 agrees with 28 modulo 4.
* 400 and 396 each agree with 60 modulo 4. In addition 396 lies in $R_1$.

Each of these five labels must be present. The result places no further restriction on 240, 420 or 540.

## Physical lengths and charges

By [the forced residue of 60](../twins1111/README.md#conditional-theorem) use orientation `1111`, position `000` of 180 and case F at 5. Thus 180 lies in the even half of $q$ in transformed coordinates $x=2q$ on the large parity. Use [the same F comparison](../even1111T/README.md#the-four-digit-cases) with 70 omitted on the odd half in region 0, the count of forbidden children and all placements for 198, 270 and 378. Both large regions retain 81 rows. Maximize the low charge at each label over a single compatible address modulo the greatest common divisor of the label and 24. Take unprescribed addresses as in [the location result for 330, 378 and 396](../loc1111/README.md).

First take 336 outside even $q$ in region 1. Then take each remaining octant $u=0,2,4,6$ of 336 in region 1 with 750 outside region 0. Both comparisons use all four choices at 352 and 448. The margins are positive. Henceforth mark 336 at one such $u$ and 750 throughout region 0. Use [the octant charges and physical increments](../even1111T/README.md#addresses), adding $1/7$ at 7 for 336 in its octant of region 1 and $1/125$ at 5 for 750 in region 0.

For 196 outside even $q$ on the large parity, maximize its charge over the three nonzero residues modulo 4. Both 352 and 448 are free. The comparisons exclude this possibility, so retain residue zero modulo 4 at 196. As $196=4\cdot49$, add $1/49$ to the sum of singleton lengths at 7 throughout even $q$ in **both** large regions. This affects the high and pure terms by [the same rule as for 1010Y](../common180T/README.md#marking-196-at-7).

For 400 outside odd $q$ on the large parity, maximize its charge over residues $r\bmod8$ with $r\not\equiv2\bmod4$. All four parity strings give positive margins. Thus 400 occupies an octant $j=1,3,5,7$. Give it residue $2j\bmod8$ and include its individual length $1/25$ at 5 throughout that octant in both regions. The sums at 5, in thousandths, become
```math
\begin{aligned}
1000a_0&=456+240[q\text{ odd}]+200[q\equiv1\bmod4]+40[q\equiv j\bmod8]\\
&\qquad+200[q\text{ even},\ y\equiv0\bmod3],\\
1000a_1&=208+40[q\text{ odd}]+200[q\equiv1\bmod4]+40[q\equiv j\bmod8]+200[y=X],
\end{aligned}
```
where the third of 180 is normalized to zero in region 0 and the ninth of 270 is $X$ in region 1. The maxima are at most 936 and 688. Use these lengths in the mixed discounts and in high and pure prices. In region 0 only the third matters. Sort the three resulting binary band means with equal multiplicity, taking the two smallest for the outer high average and all three for the pure average.

Every pair of octants excludes ELL, ELS and ESS. For ESL, separate the even half of $q$ at 396 in region 1. There are just two compatible residues modulo 12 for 396 in that region, namely 4 for the even half and 10 for the odd half. Subtract the difference between the maximum over these two and the charge for residue 4. On the even half of region 1 add the length $1/11$ of 396 at its ternary third, since $396=4\cdot9\cdot11$. Use all three choices of this third in the [physical calculation](../odd1111T/README.md#further-physical-lengths-in-region-1) before taking maxima over the placements. This gives another positive comparison in every pair of octants.

These calculations allow absence by nominal assignment in the outside cases for 336, 750, 196 and 400. The [earlier result at 396](../loc1111/README.md#conditional-theorem) already requires that label. Only ESL with 396 on odd $q$ and the specified addresses remains.

## Verification

The [verifier](verify.py) partitions 2,160 address combinations, with 2,144 excluded and 16 remaining, one per pair $(u,j)$. The [transcript](replay.txt) uses 39 files in 104 comparisons with 10,017 regional tests including 2,958 double events. Every use recomputes the charges and physical widths, including when a single file is used for different octants. The minimum normalized margin times $10^{15}$ rounded down is **104,509,523**.

The first four entries in each output row give the restrictions at 750, 400, 196 and 396. For the first three labels $-2$ means free. At 750 use $-1$ for outside region 0. At 196 or 400 use $-3$ for the outside cases specified above. Otherwise these positions give the region of 750, octant of 400 and half of 196. At 396 use $-1$ for either half in region 1 and zero for even. The remaining fields follow [the main verifier for five other tuples](../even1111T/README.md#exact-checks).

Run here with [the two external inputs](../choice389/README.md#replay). The flags `--fast --paired` enable the optional integer accelerators. Add `--cross` to those flags to recheck the altered mixed prices in Python.

```sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
```
