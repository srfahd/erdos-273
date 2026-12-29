# Locating 336 when 40 and 100 differ from 28

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In the original coordinates suppose that 40 and 100 both differ from 28 modulo 4. Write $R_0,R_1$ for the progressions modulo 6 containing the classes at 30 and 42 respectively.

**The class of 336 lies in $R_1$ and agrees with 28 modulo 4. Both 112 and 336 have a private point in $R_1$, and their digits modulo 7 each differ from those of 28 and 42.**

## The address at 336

Apply [the preceding regional comparisons](../loc1110Y/README.md#conditional-theorem). The orientation is `1110Y`. In transformed coordinates on the large parity $x=2q$ we have 112 at octant zero and 28 on even $q$. Keep 270 in region 0 and 198, 330, 378 and 396 in region 1. Use [the same domains and estimates](../loc1110Y/README.md) with the full price of 70 in region 0, the double event for 70 and 210 in region 1 when applicable, and the same tail bound. At 5 retain the [overlap saving in region 0](../t355/joint.md#recovering-the-overlap-at-5) when there are 81 rows. In `330T` use the ordinary excess bound for the 80 retained rows. Neither 180 nor 240 nor 420 is restricted.

The price of 336 is the maximum over a **single** compatible residue $r\bmod24$ of its weighted sum across the tests. To test the complement of the asserted location, admit $r$ when

$$
r\not\equiv4\pmod6\quad\text{or}\quad r\not\equiv0\pmod4.
$$

On the D tuples leave 352 and 448 free. On the T tuples separate both parities at each of these labels, including nominal choices in case of absence. For every comparison except `333T` with string ELL or ESL use the charge above without a physical length from 336.

In those two exceptions split the complement into thirteen cases.

* Use the larger of the small-region charges, maximizing over odd $r$. Include absence and any class with no active points by nominal assignment.
* In region 1 take each of the four odd octants $j$ of $q$ separately. Require $r\equiv4\bmod6$ and $r\equiv2j\bmod8$.
* In region 0 take each of the eight octants $j$ separately. Require $r\equiv0\bmod6$ and $r\equiv2j\bmod8$.

At a marked octant in a large region add $1/7$ to the sum of singleton lengths at 7 there, on every retained row of that octant, since $336=16\cdot3\cdot7$. This affects only high and pure bounds. Use the same mixed price kernels as before.

## Physical lengths

Let $a,b,c$ denote the individual singleton sums at 5, 7 and 11. In the following formulas let $J_z$ be 1 on the marked octant of 336 in region $z$ and 0 elsewhere. Set both indicators to zero if no octant is prescribed.

In region 1 let $y=0,\ldots,8$ index ninths with 126 on $y\equiv0\bmod3$. Take **all** choices of a ninth $W$ at 378 and a third $t$ at 198. We use

$$
\begin{aligned}
1000a &=208+40[q\text{ odd}]+200[q\equiv1\bmod4],\\
7b&=1+[q\text{ even}]+[q\equiv0\bmod8]+[y\equiv0\bmod3]+[y=W]+J_1,\\
11c&=2+[y\equiv t\bmod3].
\end{aligned}
$$

The added lengths hold because $378=2\cdot27\cdot7$ and $198=2\cdot9\cdot11$. Use the [ordinary bound off the common digit](../full331/README.md#an-additional-discount-off-the-common-digit), excluding 10 throughout region 1 and 40 in quarter 1. As in [the earlier ninth calculation](../odd1111T/README.md#further-physical-lengths-in-region-1), sort binary values within each ninth, compute the indicated band mean and sort those means over the nine ninths. Each mean occurs nine times. When only 80 rows remain, discard one copy of the least value. Take the maximum for the inner bound, the smallest $n-27$ retained values for the high outer average and all $n$ values for the pure average. Maximize each coefficient over the placements after these operations.

The region 1 function also accepts a marked half $h=0,1$ of 396 for use in subsequent comparisons. In that case add $[q\equiv h\bmod2,\ y\equiv V\bmod3]$ to $11c$ and maximize over all thirds $V$ as well, since $396=4\cdot9\cdot11$. The present verifier leaves the half free and uses no such increment.

In region 0 keep the ordinary calculation. Only in `333T` with a marked octant there do we need to insert $J_0$ explicitly. Put 270 on ninth zero and use

$$
\begin{aligned}
1000a&=448+240[q\text{ odd}]+200[q\equiv1\bmod4]+200[y=0],\\
7b&=[q\text{ even}]+[q\equiv0\bmod8]+J_0,\qquad 11c=1 .
\end{aligned}
$$

Here 10 and 30 exclude two whole digits off the common digit, and 40 excludes a third in quarter 1. Compute the physical coefficients before sorting as above. With 81 rows, use the band mean for the marked ninth once and the other mean eight times.

## Private points

The [verifier](verify.py) gives positive margins throughout, contradicting the nonpositive bound required of a cover outside the asserted location. Removing a redundant 336 would preserve the hypotheses and give the excluded case of absence. Its private point implies that its digit at 7 differs from those of both 28 and 42, as each divides 336 and the other coordinates agree.

Now 112 divides 336, so the two classes are disjoint by necessity of 336. If 112 had no private point in $R_1$, its private points would all lie in $R_0$ since the third odd progression is covered by 6. Put 336 on the intersection of 112 with $R_0$, a class modulo $\operatorname{lcm}(112,6)=336$. Move 112 to the projection of the old 336. This covers the old 336, and nonprivate points of the old 112 remain covered by unchanged labels. The resulting cover would still satisfy the hypotheses but have 336 in $R_0$. This proves the assertion on 112. Its private point in $R_1$ rules out the digits of 42 and 28 there.

## Reproduction

The [transcript](replay.txt) uses 39 files for 54 comparisons with 4,968 regional tests, including 1,746 double events. Each line gives the tuple, parity string, region and octant at 336, tests, double events and normalized margin multiplied by $10^{15}$ and rounded down. Region $-1$ denotes the unsplit complement, region 3 the two small regions together, and octant $-1$ an unmarked position. The minimum scaled margin is **1,604,655,274**.

Run here with [the external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the integer accelerators.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~

The [independent audit](audit.py) checks all 635 distinct sets of new high and pure widths against integer survival numerators. It expands the 27 placements of the third of 198 and ninth of 378 in region 1 and sorts the individual ternary rows with multiplicity. The [audit transcript](audit.txt) covers 320 sets in region 0 and 315 in region 1, including 58 with 80 rows. Run here without external inputs.

~~~sh
python3 -Bu audit.py
~~~
