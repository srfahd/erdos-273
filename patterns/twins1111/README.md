# The forced residue of 60 in 1111

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In the original coordinates suppose that 40 and 100 differ from 28 modulo 4 and that 270 lies in the progression of 42 modulo 6. Write $a_m$ for the residue at $m$ and $G$ for the common digit modulo 5 of 70 and 210. Then **only the tuples `333T` and `555T` remain** and **the class of 60 is determined** by

```math
a_{60}\equiv a_{30}\pmod 6,\qquad
a_{60}\equiv a_{28}+2\pmod 4,\qquad
a_{60}\equiv G\pmod 5 .
```

The digits of 10, 30, 40 and 60 modulo 5 are distinct. **The classes of 100 and 150 use distinct children modulo 25 of the fifth digit.** In `555T`, 180 lies in the progression of 30 modulo 6 and agrees with 28 modulo 4. In `333T` the only alternative left by this comparison has 180 in the progression of 42, opposite 28 modulo 4, with parity string ESL. Whenever 180 is in the progression of 30, its digit modulo 5 is that of 40 or 150.

## Reduction and positions

The [location of 60](../quarters1103/README.md) and [exclusion of 1011](../finish1011/README.md) give the first two congruences. Thus the key is `1111`. The [D exclusions](../bothD/README.md) and the [five T exclusions](../even1111T/README.md) leave only `333T` and `555T`. Both retain 81 rows in each large region. With the transformed coordinate $x=2q$ use [the same domains, positions and physical lengths](../odd1111T/README.md#hypotheses-and-positions) with 112 at octant zero. In region 1, the progression of 42, retain the ninths of 270 and 378 and the third of 198 in the high and pure terms. Keep 330 and 396 there as well for their charges. Leave 240, 336 and 420 unrestricted.

A direct comparison B excludes `010`, `100` and `101` in each tuple and `300` in `333T`. This calculation keeps the full price of 70 in region 0, the progression of 30. The remaining cases are `000`, `110`, `111` and, in `555T`, `300`. Distinguish ELL, ELS, ESL and ESS for 112, 352 and 448, permitting nominal choices at absent labels. In particular no remaining position of 180 intersects quarter $q=1\bmod4$ in region 0.

## Quarter 1 of region 0

Use the [partition at 5](../g333/README.md#three-alternatives). On each row of this quarter the four digits at 10, 30, 40 and 60, and the two children at 100 and 150, have nominal sum $22/25$. Including 250 gives $888/1000$.

* H covers any overlap among the first six restrictions. Its size is at least $1/25$. Apply [the truncated saving](../t355/joint.md#recovering-the-overlap-at-5) on the quarter. At cap $i/1000$ the additional demand per unit area of a containing test of binary depth $l$ is $40/(2^{3-l}(1000-i))$.
* Otherwise the four digits are distinct and the two children are disjoint in the remaining digit. Since [10, 30, 40 and 70 have distinct digits](../more40/README.md), either both children use $G$ (case J), or 60 uses $G$.

For J use the [two-endpoint comparison](../mark100/README.md#a-shorter-event-for-both-targets) with 60 on the odd half. For a test with binary support $B$ in a large region $z$ check

```math
 i\le \min_{q\in B}
 \big(208+240[z=0]+200[q\equiv1\bmod4]+40[q\text{ odd}]+200[z=0,\ q\text{ odd}]\big).
```

This retains the contributions of 10, 250, 30, 150, 40, 100 and 60 where present. It guarantees no spare capacity on the full physical list. In region 0 the child at 150 is always excluded, and on a test contained in the odd half the child at 100 is excluded in either region. Put $k=[z=0]+[B\text{ entirely odd}]$. Then $G$ has mass at most $(5-k)\gamma_5/25$. Use weight $k/4$ on the kernel of depth two at 5 and the rest on the ordinary kernel. Shorten 70 in region 0, and 70 **together with** 210 in region 1. This is a single mixture for the shared event. If the cap check fails use the ordinary price.

All H and J comparisons are positive. Thus 60 must use $G$. In `000` if 180 uses $G$ too, case S omits 70 on the odd half and on the third of 180 in the even half of region 0. Use the [same two-set omission](../g333/README.md#the-digit-of-180-in-000) with equal weights on ternary depths zero and two. Every S comparison is positive. Since [180 has a private point](../private60/more/README.md), in `000` the digits of 10 and 30 are impossible by containment. This leaves those of 40 and 150.

## The last comparisons

In F omit 70 on odd $q$ in region 0 because 60 uses $G$. In whole tests compress 70 to binary depth two. In the even half retain its full price. For high and pure terms use [the count off the common digit](../case000/README.md#a-sharper-upper-bound-off-the-common-digit). At least

```math
 5(2-z+[q\equiv1\bmod4])+[q\text{ odd}]+[z=0]
```

children modulo 25 outside $G$ are forbidden. This counts 10, 30, 40, 100 and 150 wherever active. On the support of 180 in `000` replace the count by 15 from 10, 30 and 180 alone. In other positions ignore 180 in this count. Keep its compulsory length at 5 in the physical sum. Form the two-layer bounds before sorting and maximizing over the marks, as in [the ninth calculation](../odd1111T/README.md#further-physical-lengths-in-region-1).

The [signed transcript](replay.txt) gives positive margins except in F for `000` in both tuples at all four strings and `110` and `111` in `333T` at ESL. Negative margins leave those cases undecided by these vectors. A string E covers all four choices in B. Each reused vector has its physical coefficients recomputed for the indicated case.

## Exchanges

The congruences determine one class modulo 60 since the moduli have least common multiple 60. Thus **the private points of 60 occupy at least two residues modulo every admissible strict multiple $m$ of 60 which is absent or disjoint from 60**. In an irredundant cover this includes every admissible strict multiple, since intersection would put the entire class at $m$ inside 60. It applies in any cover here to [240](../more40/README.md) and [420](../more70/README.md), both of which have private points. In particular the private points of 60 occupy at least two digits modulo 7 even when 420 is in region 0.

Indeed, suppose the private points of 60 are in one class modulo $m$. Put $m$ on that class. If $m$ was absent, remove 60. If it was disjoint from 60, move 60 to the reduction of the old class of $m$ modulo 60. The old class of $m$ is then covered, and every nonprivate point of the old 60 remains covered by an unchanged label. The frame, pair, condition on 88, residues at 28, 30, 40, 42, 70, 100 and 270, and the six tuple labels are unchanged. Reapply the theorem to this new cover. It requires 60 at its old residue, a contradiction in either case. The disjointness condition matters since removal of an old class lying inside 60 could expose additional points.

Also [the exchange of 30 with 60](../more70/exchange.md#the-private-points-of-30) now forces the private points of 30 to meet both halves modulo 4.

## Reproduction

The [verifier](verify.py) checks the 6,250 assignments in the digit partition and 99 comparisons from 26 files. Of the 9,214 regional tests, 3,436 use a double event. The least of the 89 positive normalized margins, scaled by $10^{15}$ and rounded down, is 1,253,113,092. The check includes the signs of the ten negative margins.

Run here with [the two external inputs](../choice389/README.md#replay). The flags `--fast --paired` enable the optional accelerators. Add `--cross` to recompute the altered mixed prices in Python.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
