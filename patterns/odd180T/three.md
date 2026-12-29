# An odd-half 180 in region 1 in 333T

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In `333T-1010Y` suppose **180 lies in region 1**. Then the following hold simultaneously in the transformed coordinates $x=2q$ on the large parity, with 28 at even $q$ and 40 at $q=1\bmod4$.

* Both **240 and 750 are necessary in region 0**, the progression of 30 modulo 6. The octant of 240 has $q=3\bmod4$.
* The digit of 270 modulo 5 is the common digit $G$ of 70 and 210.
* The digits of 40, 60 and 240 modulo 5 are equal.
* The five digits of 10, 30, 40, 270 and 150 are all distinct. The residues of 100 and 150 agree modulo 5 and differ modulo 25.

This leaves a possible configuration. There is no assumption on the addresses of 400, 420, 432 or 576.

## Setup

By the [first comparison](../where180T/README.md) only `110` and `111` are possible in region 1. Use [the same physical calculation as for 555T](README.md#the-physical-calculation), now on the `333T` domain. The 36 pairs of positions of 336 and 378 remain available throughout. The only place we mark 750 in the physical sums is in the last two comparisons, `even` and `odd`, where it contributes $1/125$ at 5 throughout region 0. For `odd` and for `both` with parity string ESL we distinguish all addresses of 400 as in the 555T calculation. In other cases it is unrestricted. The nominal lengths used for mixed discounts and high and pure bounds omit 240 throughout. For the overlap argument we will sometimes use its actual position.

Denote the ninth of 270 by $Y$ in region 0. H0 is the even half on $Y$, and H1 is quarter 1 on $Y$. By overlap here we mean a saving of at least 40 in units of $1/1000$ of the 5-axis. Use [the truncated rule](../t355/joint.md#recovering-the-overlap-at-5). For a selected list of singletons of nominal sum $A$ and overlap $O$ (sum minus union), both in these units, a saving up to $\min(O,(A-800)_+)$ is available. Additional labels can only increase this quantity. In a region 0 test of binary depth $\ell$, a total saving of $b$ units across individual pairs of octants and ninths gives extra demand per unit of tested area
```math
\frac{b}{9\cdot 2^{4-\ell}(1000-i)}
```
at cap $i/1000$. We apply savings on the physical cells before compression.

## Forcing the common digit at 270

Use the [three alternatives at 5](../pure576/odd180.md#a-split-at-5). The following two comparisons have positive lower bounds.

* `child` uses H1 overlap and the shortened event for 70 from the digit $G$ at 150.
* `both` uses H1 and H0 overlap. Include the H1 credit on every intersection with a test. Use the full H0 saving in the even half and half the available H0 saving in whole-region and even-quarter tests.

These exclude 270 outside $G$. They also exclude **150 on $G$** after 270 has been placed there. Indeed this would make 150 a child of the forbidden digit of 270 on both H0 and H1, so `both` would apply again.

All following comparisons use `G270`, omitting 70 on $Y$ in region 0. This omission is compatible with overlap savings. Regardless of which additional lengths coincide with 270, the truncated measure avoids the forbidden union and hence avoids the whole digit $G$ on $Y$. On other ninths the ordinary kernel applies before taking the [mixture after compression](../fine70/README.md#when-270-has-digit-g).

## Placing 240 and 750

The tests `outside240` and `outside750` take the maximum weighted charge over addresses outside region 0 at the respective modulus. These use every residue $r$ modulo $\gcd(24,m)$ not divisible by 6. Absence is included by using the indicated price nominally. Both tests give positive lower bounds. Both labels are therefore in region 0 and have private points there, since deleting a redundant one would preserve the hypotheses.

The comparison `octant` puts 240 in one of quarters 0, 1 and 2, one at a time. This fixes its price residue $r\bmod24$ by $r\equiv0\bmod6$ and $r\equiv2u\bmod8$ for quarter $u$. Its particular octant in that quarter is immaterial here. Every test meeting the quarter contains that entire octant.

In that octant there are five whole digits on $Y$, from 10, 30, 240, 270 and either 60 for even quarters or 40 for quarter 1. If any two repeat, save 200 on $Y$, since the nominal sum of those digits alone is 1000. Otherwise the four digits other than 270 are exactly the four distinct from $G$. On **each of the eight ninths outside $Y$**, 150 must meet one of these four digits, since it is off $G$. The four whole digits and 150 have nominal sum 840 there, so each such cell saves 40. In either case we may use **200 units summed over the nine ninths** of the octant. The positive lower bounds leave just quarter 3.

## The remaining digits

Both final comparisons keep the addresses of 750 and 240 just established. They use the full mixed price of 240 at that address. Its length is used only when proving the saving, so the high and pure bounds and the mixed discount may keep their weaker sums without that length.

The `even` comparison excludes overlap on H0. Indeed such an overlap gives at least 40 units on each of four even octants, hence 160 on the whole region or the even half, and 80 on each even quarter. This leaves 10, 30, 60 and 270 on four distinct digits with 150 on the fifth.

The `odd` comparison takes 80 units in the whole region and in the test on the odd half, with none in single-quarter tests. These units are available in either of the following situations.

* In quarter 1 on $Y$, among the four whole digits of 10, 30, 40, 270 and the two children 100 and 150 there is an overlap. Then each of two octants saves at least 40. The nominal sum of the six lengths is 880.
* If those six are disjoint, 100 and 150 are different children of the remaining digit. Suppose 240 differs from 40 modulo 5. On $Y$ in its octant of quarter 3, either 240 repeats one of 10, 30 or 270, or 240 covers both children 100 and 150. In either case the saving is at least 80 since the nominal sum with 240 replacing 40 is again 880.

The positive bounds exclude both situations. The fifth digit containing 150 is the same in H0 and H1, so 60 and 40 agree modulo 5. The second exclusion gives 240 on this same digit as 40. This proves all assertions.

## Verification

The [independent partition check](digits.py) normalizes 10, 30 and $G$ to 0, 1 and 2. The [private points](../third180/README.md#three-alternatives-at-5) put 40 and 60 off these three digits. Each may be on 3 or 4. Allow all first digits for 240, all residues modulo 25 for 100 and all such residues off $G$ for 150. With just these labels and 270 the check tests the octant bounds and digit conclusion. The [10,000 assignments](digits.txt) leave 40 possibilities.

The [verifier](three.py) uses the [same two external inputs](../choice389/README.md#replay) and flags as the 555T calculation. The [replay](333T/replay.txt) lists the parity string, price method, comparison, quarter of 240, octant of 400, counts of tests and double events per code and the margins for `110` and `111`. In the position columns −1 means unmarked and −2 at 400 means small or absent. The 29 files give **152 positive comparisons**, 13,774 tests and 4,786 double events. The minimum normalized lower bound, multiplied by $10^{15}$ and rounded down, is **1,963,472,723**.

~~~sh
python3 -B digits.py
python3 -Bu three.py "$NOTE25" "$UPDATE"
~~~
