# Locating 352 when 180 lies in the opposite half of the progression of 42

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses used to locate 336 in quarter 3](../three336Q/README.md#conditional-theorem). Thus the word is `0100100`, the geometry `555T` and the orientation `111`. The quarter of 88 is 3 and the normalized eighth of 112 is 0. Write $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively. Make three additional assumptions in $R_1$.

* The classes at 198 and 396 lie on the same third.
* The classes at 126 and 378 lie on the same third.
* The class at 180 lies in $R_1$ on the half $K$ opposite to the half $H$ of 28.

**The class at 352 lies in the quarter of 88 and has a private point.** In particular its digit modulo 11 differs from that of 88, since $88\mid352$.

## Proof

Use [the placement of 336](../three336Q/README.md) and [the parity of 400](../parity400Q/README.md). Suppose 352 is absent or outside quarter 3. Start with the positions `3dL0yueh` of [the triple comparison](../tripleDV/README.md#the-688-positions). The first two additional assumptions say $y=e$ and $3\mid u$. These leave 22 tags. In B there are four choices for $(y,u)$, in C three and in each of D and F two, with two choices for $h$ throughout.

In transformed coordinates write $x=2t$ on the large parity and $x\equiv1+3j\bmod27$ in $R_1$. Use the price domains and physical counts from [the calculation for 336](../three336Q/README.md#the-positions) with the following changes.

* Require $x\equiv4\pmod{12}$ at 336.
* Require $x\equiv10\pmod{12}$ at 180. Append its third $v=0,1,2$ as the final character.
* At 352 allow $x\not\equiv6\pmod8$. This includes absence by nonnegativity of the corrected maximum.
* At 400 require $x\equiv0\pmod2$. In the six tags with $h=1$ and $y\ne0$, distinguish $t$ even, denoted H, from $t\equiv s\pmod8$ with $s=1,3$. Indeed exchanging sibling eighths $5\leftrightarrow1$ or $7\leftrightarrow3$ and carrying finer descendants along preserves all quarters, the prescribed eighth of 112 and both half restrictions at 180 and 336. Use the character H, 1 or 3 before $v$ for these six tags, R for all others.

There are $16\cdot3+6\cdot3\cdot3=102$ comparisons. In $R_1$, first increase the individual length at 5 by 200 thousandths if $t$ is odd and $j\equiv v\bmod3$. Then for cases 1 and 3 increase it by 40 thousandths if $t\equiv s\bmod8$. Omit an increase whenever it would raise the length above 648 thousandths. These marks use $180=4\cdot9\cdot5$ and $400=16\cdot25$. Keep both full prices. Neither mark duplicates a deduction at 7 or 11.

Neither ternary union applies, so there is no union price requiring the excess discount. The ordinary comparison uses the physical length at each cell. Keep the rectangle of 462, the grouped pair 70 and 210, the mark of 330, all [296 increments](../all296DV/README.md) and the original credits and clipped prices in $R_0$. Neither 336 nor 352 is individually marked.

All margins are positive. Removing a redundant class at 352 would preserve the hypotheses, including privacy of 270. This proves the private point assertion.

## Verification

The [verifier](check.py) uses [eleven integer lists](weights.gz) shared by B and C, and by D and F. For each of B and D use two lists for R according to $h$, and one list apiece for H, 1 and 3. For D and F with suffix 10 or 12 use one extra list. Recompute the prices and counts in each comparison. Normalize the base, intersection saving and each increment separately by the total regional weight, round each down in units of $10^{-15}$ and sum. There are 12,407 regional tests per mode. The least resulting floor at `3CL0101111` is 137367823 in both [fast](fast.txt) and [signed](signed.txt) arithmetic.

The [audit](audit.py) checks [528 raw placements, 3,210,144 addresses and 229,572 cells](audit.txt) with multiplicity. For the increments [the separate integration](../all296DV/intervals.py) checks 56,924 rates and 1,748,994 address corrections. The [price review](review.py) checks [16,544 clipped prices](review.txt) by direct integration.

Use [the external inputs and evaluators](../even420V/README.md#verification) from this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
