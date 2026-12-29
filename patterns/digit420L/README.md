# A third common digit at five when 420 and 210 lie with 30

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) and word `0101100`. Use the original coordinates and denote the residue at modulus $m$ by $a_m$. Let $R_0,R_1$ be the progressions of 30 and 42 modulo 6 respectively. Assume 210 and 420 both lie in $R_0$. Then

$$
a_{70}\equiv a_{210}\equiv a_{420}\pmod5.
$$

**Their three digits modulo 7 are pairwise distinct.** Indeed 70 divides 210 and both divide 420. Agreement modulo 7 of any pair would imply containment of the larger modulus class in the smaller since the residues are odd and 210 and 420 are both in $R_0$. This contradicts the private points at [210](../odd210L/README.md) and [420](../odd420L/README.md).

## Proof of agreement at five

Use [the placement of 270, 462 and 378](../chain462L/README.md) and its prerequisites. In the [35 geometries](../loss0100/README.md#geometry) on 108, 162, 486, 96, 192 and 256, charge 10, 22, 28, 40, 70, 88, 100 and 250 on both large regions. Charge 30, 150, 210 and 420 in region 0, and 42, 60, 66, 126, 198, 330, 396, 462 and 378 in region 1. Charge 270 in either large region.

Write $G$ for [the common digit of 70 and 210 modulo 5](../digitL/README.md). Suppose $a_{420}\not\equiv G\pmod5$. Use the [ordinary prices](../digitL/README.md#prices-before-using-the-digits) everywhere except for mixed prices in region 0 at cap $d/1000$ on 5 with $d\le448$.

### Two intervals for the mixed loss

Fix the physical binary and ternary coordinates in region 0. Both 70 and 210 are active there. The class at 420 is active on its binary half since $420=4\cdot3\cdot5\cdot7$. Each of these three labels adds one individual condition of length $1/7$ at 7 on its required digit at 5. Use the same singleton measure as for the ordinary prices, with

$$
v=\frac{200}{1000-d},\qquad \alpha=1-v.
$$

The individual conditions at 5 from 10, 30, 150 and 250 already supply $448/1000$ of length throughout the region. There is no spare capacity used for target suppression. For mixed prices only, truncate the compulsory length in thousandths to 600. Writing $q$ for the physical binary quarter, $s$ for the quarter of 40 and $k$ for the half of 100 gives

$$
L_q=\min(600,448+200[q=s]+40[q\equiv k\pmod2]),\qquad
u=\frac{L_q-d}{1000-d}.
$$

The total mass at 5 is at most $1-u$, with $0\le u\le1-2v$. Truncation weakens only this upper bound. The ordinary mixed singleton loss, high, pure and unlisted bounds retain their original hypotheses.

Consider the following two events at 5.

* On the entire physical region use the event of digit $G$. Its mass is at most $v$.
* Where 420 is active, use the union of digit $G$ and the digit of 420, with upper mass $2v$. Elsewhere use digit $G$ alone with upper mass $v$.

Counting one individual condition at 7 on each event gives exactly the contribution of the three named labels to the sum of lengths at 7. Repeated digits at 7 do not invalidate this upper bound. The [pair loss](../rederive339/README.md#pair-loss) depends on this sum and is increasing and supermodular in all the input labels. Apply the [initial interval bound](../rederive339/README.md#singleton-loss-and-spare-capacity) with these two events and the usual bounds on all other labels. On the first interval of length $v$ there are **two** additional conditions, accounted for by the ordinary positive ranks of 70 and 210. On the next interval of length $v$ there is **one** additional condition exactly on the binary half of 420. No other positive-depth requirement at 5 has an upper interval extending beyond the first $v$.

Let $C$ denote the pair loss on the active labels prime to 5. Let $C_{420}$ use the same labels with a further length $1/7$ at 7 when 420 is active. The entire rank-zero contribution at 5 is bounded by

$$
(1-u-2v) C + v C_{420}.
$$

The two coefficients are nonnegative. Equivalently use the ordinary mixed comparison omitting 420, subtract $(u+v)C$ and add $v C_{420}$. All other labels retain their ordinary positive ranks. The four compulsory labels reaching the cap have binary depth one and ternary depth at most one, so they are still active everywhere after compression. Thus the usual positive-rank formula with its interpolation on arbitrary prefixes gives the same bound at the full compressed active list.

### Compression and verification

The term $C_{420}$ is a pair loss with 420 treated as prime to 5 and with its binary depth two intact. Its constant coefficient allows ordinary compression. The varying coefficient of $C$ uses the [binary rule](../joint0003/README.md#the-binary-calculation). The four truncated lengths are $448,448,488,600$ or $448,488,488,600$ in increasing order, with least possible mean 496. Use $u=(544-d)/(1000-d)$ at binary rank one and $u=(448-d)/(1000-d)$ at every other rank. Both replacements preserve nonnegativity. The remaining positive-rank and singleton terms are increasing and supermodular by the [ordinary interpolation argument](../rederive339/README.md#singleton-loss-and-spare-capacity). Thus one may telescope in the given common order. In particular removing 420 from the ordinary order and retaining its relative position among the labels in $C_{420}$ realizes exactly this comparison.

The [integer calculation](check.py) uses a virtual depth zero at 5 for 420 in the bonus term and downward bounds on each subtracted increment. The [rational calculation](confirm.py) clears the denominator $1000-d$ and integrates signed events before rounding. The [audit](audit.txt) covers the 4,096 nominal assignments including the two placements of 270, and checks 3,592 cap and orientation combinations.

The 35 files give 64 checks of 1,341 regional tests and 4,113 shape records. The minimum normalized floors are 288790865731 in the [integer run](replay.txt) and 288790865732 in the [rational run](confirm.txt) in units of $10^{-15}$, both in `555T`. Their positivity contradicts the comparison required for a cover.

The argument requires 420 in $R_0$ and makes no claim about its digit in $R_1$.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and run in this directory with assertions enabled. Both main commands accept a final `--fast` after building the [optional accelerators](../col88/README.md#reproduction).

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py
~~~
