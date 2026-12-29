# Two quarters of 600 and the remaining octants of 240

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In the original coordinates suppose that 40 and 100 differ from 28 modulo 4. In `333T-ESL` suppose 180 belongs to the progression of 42 modulo 6, called region 1. Then **240 and 600 lie in the progression of 30 modulo 6**, called region 0.

Write $x=2q$ on the transformed large parity, with 112 at octant zero and 40 at quarter 1. Let $p,t$ be the octants of 400 and 240 modulo 8 in $q$, and let $u$ be the quarter of 600 modulo 4 in $q$. Write $C,D$ for the digits of 40 and 100 modulo 5 and $F$ for the three children of $D$ modulo 25 other than the two children at 100 and 150. A leaf denotes a residue modulo 125.

* **$u$ is 2 or 3.**
* **Either $t$ is even or all of the following hold.** We have $u=2$, $(p,t)=(3,7)$ or $(7,3)$, 270 has digit $D$, 240 has digit $C$ and the leaves at 250 and 750 both belong to $F$.

## Setup

By [the location of 750](../away750Y/README.md) and [the two codes](../next180Y/transfer.md) use `110` with 750 in region 0. By [the location of 400 and 600](../move600Y/README.md) the octant $p$ is odd and 600 is in region 0. Use the same price and length rules for these labels and distinguish all four even octants $j$ of 336. Use [the even half at 196](../next196Y/README.md) and, except in the three base cases below, the odd half at 396. For 396 take address 10 modulo 12 and add $1/11$ in that half on its ternary third in region 1, using all $9\cdot3^3$ placements before maximizing each bound. In the base cases leave the half of 396 free and omit this length.

When testing 240 outside region 0, allow every charge address outside that region and use no length. When marking octant $t$ in region 0, the factorization $240=16\cdot3\cdot5$ adds $1/5$ there at 5. Take the unique charge address modulo 24 congruent to $2t$ modulo 8 and to zero modulo 3. As usual include marked lengths in all applicable mixed discounts, high and pure bounds before sorting. The [ordinary excess](../pairs550/mark.py) is computed with those lengths.

## Credits and widths

Use thousandths for lengths at 5. Denote the ninth of 270 by $Y$. Write $b_i$ for the sum of $v/(216(1000-a))$ over tests in region 0 containing quarter $i$, with weight $v$ and cap $a/1000$ at 5. Let $b_{\ast}$ be the corresponding sum for tests containing both odd quarters. Thus a credit of 8 on one octant in a single ninth contributes $4b_i$ for that quarter. Credits below are **additional** to ordinary excess. Use the minimum over alternatives when the same comparison covers several. Every credited cell retains at least 800 thousandths, so [truncation](../odd180Y/README.md#compatibility-with-the-price-bounds) applies.

We use [the two possible digits](../G270Y/README.md) of 270. At least one of the leaves of 250 and 750 belongs to $F$ by [the leaf comparison](../next180Y/transfer.md). These leaves differ by necessity of 750 and divisibility by 250.

For the cases marked 1, 2 and 4 below, both leaves belong to $F$. Strengthen [the width outside the common digit](../case000/README.md#a-sharper-upper-bound-off-the-common-digit) $G$ at 70 and 210. In units of a whole digit, in region 0 increase the count of forbidden residues by $2/25$ for the two leaves, disjoint from the children of 100 and 150. On $Y$ use **instead** the three digits of 10, 30 and 270. In region 1 increase the count by $1/25$ for 250. In cases 2 and 4 also count the child of 400 on its octant in region 1, adding $1/5$. There 400 is in $F$ and differs modulo 25 from 250. Use the ordinary widths in the other cases.

## Excluding quarters 0 and 1 of 600

Leave 240 unrestricted. For $u=0$ and for $u=1$ with $p\equiv1\bmod4$, apply [the base calculation](../move600Y/README.md#credit-on-the-odd-half-of-region-0) directly.

For $u=1$ with $p\equiv3\bmod4$, [the residue test](../leaves600Y/README.md#consequences) puts both leaves in $F$. If 270 has digit $D$, the two children and two leaves yield $96b_3$ on $Y$. If 270 has digit $C$, it repeats 40 there in quarter 1, yielding $(200-136)b_1$. Separate the following cases.

1. If 400 lies outside $F$ or contains the leaf of 250, add another $4b_3$ in the $C$ alternative. On $Y$ in octant $p$, its child either repeats part of 10, 30, 60, 270, 100 or 150, or contains 250. The sum is 936 before the credit of 8.
2. Otherwise use the additional width restriction at 400 described above.

## The position of 240

Now $u=2,3$. For 240 outside region 0 use the ordinary additional credit

$$
\min\big((104-20[p\equiv1\bmod4])b_1,\ 80b_3+16b_{\ast}\big).
$$

For $t=1,5$ in region 0 use **no additional credit**.

It remains to consider $t=3,7$. If 270 uses $C$, keep the same additional credit in quarter 1 as for 240 outside region 0. If 270 uses $D$ and 240 differs from $C$, then on octant $t$ in each of the eight ninths outside $Y$, 240 repeats a whole digit of 10, 30 or 60 or covers the two children at 100 and 150. This yields at least $320b_3$ from 80 on each such cell, with length at least 896 before subtraction.

Suppose 270 uses $D$ and 240 uses $C$. On $Y$ in the other octant of quarter 3 the two children and at least one leaf overlap 270. This gives $44b_3$. In a test containing both odd quarters add $4b_{\ast}$ in total for the other leaf. If its digit is $C$, take the saving against 40 on a different ninth of quarter 1. Otherwise count it against a whole digit in the same cell as the first leaf. When $u=3$ also add $20b_3$. Indeed, if the digit at 600 is $D$, its child is covered by 270 in the octant without 240 on $Y$. Otherwise use a ninth outside $Y$ in octant $t$, where 600 repeats part of 10, 30, 60 or 240 and the sum is at least 936. Thus the credit for the $D$ alternative may always be taken as

$$
(44+20[u=3])b_3+4b_{\ast}.
$$

This suffices unless $u=2$ and $p\equiv3\bmod4$.

## The last pair of octants

For $u=2$ with $p,t$ both in quarter 3 make two further comparisons.

3. Test the alternatives to 270 using $D$, 240 using $C$ and both leaves being in $F$. The first two failures give $104b_1$ or $320b_3$ as above. If a leaf is outside $F$, it is covered in quarter 1 on every ninth outside $Y$, giving $64b_1$ in addition to $44b_3$ on $Y$ from the other leaf and both children. If $p=t$, also test the case where both leaves are in $F$ but 400 is outside $F$ or contains either leaf. On $Y$ in the octant without 240 we can use $48b_3$ because both leaves are in $D$. On the other eight ninths in octant $t$, 400 repeats at least a leaf since the four digits other than $D$ are present along with 100, 150 and both leaves. This adds $32b_3$.
4. For $p=t$ the remaining case has both leaves in $F$ and 400 in a different child of $F$ from either leaf. Use the stronger widths and $48b_3$.

All comparisons give positive margins, contradicting the nonpositive bound required of a cover. This leaves only the stated alternative for odd $t$.

## Reproduction

The [verifier](verify.py) uses 18 vectors in [208 comparisons](replay.txt), with 22,392 regional tests including 6,376 grouped events. Each line gives $u,p,t$, the case number (zero for ordinary comparisons), $j$, the test and grouped event counts and the normalized lower bound at scale $10^{15}$ rounded down. The code $-2$ at 240 leaves it unrestricted and $-3$ tests it outside region 0. The minimum margin is **130,771,994**.

Run here with [the two external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the accelerators. Use `--cross` with these flags to verify the altered mixed prices in Python.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
