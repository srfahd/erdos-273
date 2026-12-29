# The two opposite octants in 333T-ESL

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In the original coordinates suppose that 40 and 100 differ from 28 modulo 4. In `333T-ESL`, if 180 belongs to the progression of 42 modulo 6, then **240 agrees with 28 modulo 4**.

This is code `110`. Suppose instead that 240 is in an odd octant of $q$ on the transformed large parity $x=2q$. The [quarter comparison](../quarter600Y/README.md#conditional-theorem) places 600 in quarter 2 of region 0 and puts the octants $(p,t)$ of 400 and 240 at $(3,7)$ or $(7,3)$, with 240 in region 0. The digit of 270 is $D$, that of 100 and 150. The digit of 240 is $C$, that of 40. The two leaves at 250 and 750 are distinct and both lie in $F$, the three children of $D$ outside 100 and 150.

## The ninth of 540

Retain the [physical calculation and prices](../quarter600Y/README.md#setup) for these positions, including the even half of 196 and the odd half of 396. Keep all four even octants of 336. Use the [widths off the common digit](../quarter600Y/README.md#credits-and-widths) counting both leaves in region 0 away from the ninth $Y$ of 270 and counting the leaf of 250 in region 1. On $Y$ count only 10, 30 and 270. Take no extra width restriction from 400.

Both [540 and 810 have private points](../parityY/README.md). Each avoids the progression of 6, since 6 divides both. Use a separate three-digit code for 540.

* Code `300` takes the small parity and maximizes over odd addresses modulo 12. It uses no extra physical length.
* Otherwise write the code as $ZBV$, with three binary digits. The first is the region, the second is the half of $q$. In region 0 put $V=0$ on $Y$ and $V=1$ elsewhere. In region 1 put $V=0$ for a ninth in the third of 180 and $V=1$ for a ninth outside it. Charge 540 at $4Z+6B$ modulo 12. Since $540=4\cdot27\cdot5$, add $1/5$ at 5 on its half and ninth in region $Z$.

Include this length in the mixed discounts and in high and pure bounds before sorting. The mixed calculation at 5 in region 0 depends on the ternary coordinate only through $Y$ and the ninth of 540. The same holds for the high and pure terms there. In region 1, for mixed prices at 5 only the third of 180 and the ninth of 540 matter. Thus 0 and 1 are representatives for the two choices of $V$ after placing $Y$ and the third of 180 at zero in their respective regions. All 81 rows are retained in each region.

For high and pure terms in region 1, place the third of 126 at zero and allow every ninth of 378 and every third of 198, 180 and 396. When $Z=1$, try every ninth of 540 satisfying the condition on $V$. Group only equal multisets of the nine rows of incidence indicators of these six classes. All other compulsory lengths in this region depend only on $q$. Maximize each bound after sorting and averaging for each multiset.

## Credits in region 0

Write $b_i$ for the sum of $v/(216(1000-a))$ over tests in region 0 containing quarter $i$, with weight $v$ and cap $a/1000$ at 5. This is the coefficient of one thousandth on a quarter and a ninth. Start with the ordinary excess including 540 and excluding 810.

* Except in `010`, on $Y$ in octant $p$ there is no 540. The nominal sum in thousandths is 936. The whole digit at 270 covers 100, 150 and both leaves, giving 96 of overlap. Use $48b_3$ for this single octant. In `010` use only ordinary excess there.
* In `000` the even half on $Y$ also contains 540. The nominal sum is at least 856. The digit at 270 covers 150 and both leaves. This gives another $56(b_0+b_2)$.

Both subtractions leave at least 800. The ordinary excess at these credited cells is zero.

### Using the charge of 810

If 810 lies in region 0, it adds 200 on one twenty-seventh of the ternary coordinate because $810=2\cdot81\cdot5$. In quarter 1 and octant $t$ the previous nominal sum $A$ is at least 896, from the base 696 together with 40 or 240 respectively. Hence

$$
(A+200-1000)_+-(A-1000)_+\ge96.
$$

These cells are disjoint from both credits above. The extra credit is at least $32b_1+16b_3$ for **every** placement of the twenty-seventh, since its measure is one third of that of a ninth. There is no need to specify this placement. On other cells simply retain the previous credits, since adding a class cannot decrease overlap. The [truncated calculation](../odd180Y/README.md#compatibility-with-the-price-bounds) allows the old widths everywhere. In particular the 810 credit is only taken where the old nominal sum already exceeds 800. No change in any mixed price or width is made for 810.

For each transformed address $r$ modulo 6 let $L_r$ denote its accumulated charge at 810, with $M$ their maximum and $S$ the integer price scale. Subtract the lesser of the following two savings from the low sum, in addition to the stated credits.

$$
\frac{M-L_0}{S}+32b_1+16b_3,\qquad
\frac{M-\max_{r\ne0} L_r}{S}.
$$

The second covers every position outside region 0. This exhausts 810 for each choice at 540.

## Verification

The [verifier](verify.py) checks all 72 choices using three vectors. In the [transcript](replay.txt) the columns give the code of 540, $p,t$, the octant of 336, regional test count, grouped event count and normalized lower bound at scale $10^{15}$. All margins are positive, contradicting the nonpositive bound required of a cover.

Run here with [the two external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the accelerators. Use `--cross` together with them to recompute the altered mixed prices in Python.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~

A [separate overlap audit](audit.py) on 125 points checks the nominal lengths, the credit against the union, and the 800 threshold on [170,880 cells](audit.txt). The leaves are in either the same free child or two different free children, up to permutations fixing 100 and 150. It tests all residues of the active child of 400 or 600, the digit of 540 when present, and every digit or absence of 810 on the individual cell. Run here with `python3 -Bu audit.py`.
