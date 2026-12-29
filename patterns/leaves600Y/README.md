# A residue test for 250, 400, 600 and 750 in 333T-ESL

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In the original coordinates suppose that 40 and 100 differ from 28 modulo 4. Restrict to `333T-ESL` with 750 in the progression of 30 modulo 6, called region 0.

Use [the two remaining codes](../next180Y/transfer.md) for 180. In `001` it lies in region 0 on the half of 28 in a third disjoint from the ninth of 270. In `110` it lies in region 1 on the opposite half. The [parity restriction](../large600Y/README.md) puts 400 and 600 on the large parity. Use the transformed coordinates $x=2q$ there. A quarter specifies $q$ modulo 4, an octant $q$ modulo 8. Write $h$ for the quarter of 400 and $j\in\lbrace 0,2,4,6\rbrace$ for the octant of 336. The two digits of the column label below are the region and quarter of 600.

**The sum $S$ defined below is at most the table entry** for these positions. Let $C$ and $D$ be the digits modulo 5 of 40 and 100 respectively. By [the digit condition](../G270Y/README.md) the digit of 270 is $C$ or $D$. Write $b=[j\ne0]$ and $c=[270\text{ uses }C]$.

| Code | $h$ | 00 | 01 | 02 | 03 | 10 | 11 | 12 | 13 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `001` | 0 or 2 | 68 | 68 | 68 | 68 | 55 | 68 | 55 | 68 |
| `001` | 1 | 73 | 73 | 73 | 73 | 62 | 73 | 62 | 73 |
| `001` | 3 | 73 | 73 | 73 | 73 | 62 | 73 | $62+b$ | 73 |
| `110` | 0 or 2 | 64 | 64 | 64 | 64 | 55 | 64 | 55 | 64 |
| `110` | 1 | 68 | 65 | 68 | $68+c$ | 59 | $61+6b$ | 59 | $67+b$ |
| `110` | 3 | 70 | 65 | 70 | 70 | 55 | 67 | 55 | 67 |

### Computing the sum

Use the 125 residues modulo 125. A digit modulo 5 occupies 25 of them, a child modulo 25 occupies five, and a leaf modulo 125 occupies one. In each cell count the sum of the sizes of the following classes minus the size of their union, with every label counted once wherever active.

* Throughout the two odd quarters in region 0 count 10, 30, 60, 100, 150, 250 and 750.
* In quarter 1 add 40. In the ninth $Y$ of 270 add 270.
* If $h$ is odd, add 400 in its octant only. If 600 is in region 0 in an odd quarter, add it throughout that quarter.

Let $P$ be the sum of these overlaps over the **18 cells** formed by the two octants of quarter 1 and the nine ternary ninths. Let $Q$ be the sum over the **two cells** of quarter 3 in $Y$. Set $S=P+Q$. The octants of a quarter have the same counts apart from the location of 400, so either can represent its octant.

### Consequences

Let $F$ consist of the three children of $D$ other than the two distinct children at 100 and 150. Membership in $F$ or equality of children refers to residues modulo 25. At least one of 250 and 750 belongs to $F$ by [the preceding comparison](../next180Y/transfer.md#conditional-theorem). The new test implies the following restrictions.

* Each of 400 and 600 meeting quarter 1 of region 0 belongs to $F$. If both meet that quarter, their children are different.
* Suppose 600 meets quarter 1 of region 0. If the code is `110` or 270 uses $D$, the child at 600 differs from those of 250 and 750. In `110` both 250 and 750 belong to $F$. If in addition $h=1$ and 270 uses $D$, then 250 and 750 occupy the same child and 400 and 600 occupy the other two children of $F$.
* Suppose only one of 250 and 750 belongs to $F$ and 270 uses $C$. Then $h$ is odd, 400 belongs to $F$ and so does 600 if it meets an odd quarter in region 0. In `110` this forces $h=3$ and column 00, 02 or 03. Here 400 differs from both leaves modulo 25. In column 03, 600 also differs from both and from 400.
* In `110` with 270 on $D$, suppose only one of 250 and 750 belongs to $F$. In column 03, 600 must use digit $C$.

## Proof

Use the [signed comparisons](../next180Y/README.md#exhaustion-and-obstruction) with 750 in region 0 for each code and all four even octants of 336. We replace their credit and restrict two separate charge maxima. Keep the physical widths and all other prices unchanged.

### Truncation

In all 20 cells counted by $P$ and $Q$, four whole digits are present before adding children and leaves, except that in quarter 1 on $Y$ there are five with multiplicity. There are at least four **distinct** digits in each cell. Thus the union contains at least 100 points and the [truncated credit](../odd180Y/README.md#compatibility-with-the-price-bounds) allows the entire overlap. Indeed, after subtracting the overlap the nominal length is the union length, at least $4/5$. The surviving measure at a credited point has mass at most $\gamma_5/5$, preserving the old bounds, and it avoids the digit of 60. On the other eight ninths of quarter 3 the nominal length in thousandths is at most $696+80=776$. We claim no saving there or on even quarters.

With the [quarter coefficients](../next180Y/transfer.md#updating-the-signed-bounds) $b_1,b_3$ and earlier credit $B$, the increase in the unnormalized margin is

$$
4(Pb_1+Qb_3)-B.
$$

One point occupies eight thousandths of the 5-axis in one octant, half that amount averaged over the quarter. The two quarter coefficients are used **separately** in the calculation. The unweighted sum in the table describes the resulting signs on the finite set of attainable pairs.

### Addresses

For each of 400 and 600 recompute its [mixed price](../next180Y/verify.py) in each test, accumulating weighted charges for all transformed addresses modulo the greatest common divisor with 24. This uses exactly the same orders and labels as the signed comparison. The address of 400 is $2h$ modulo 8. For 600 in region $z$ and quarter $u$ use the unique address congruent to $z$ modulo 3 and $2u$ modulo 8. Subtract the sum of these two charges from the sum of their previous unrestricted maxima, in the same integer price scale. Divide by the scale to get the further increase in the margin. Neither label had any earlier address restriction in the signed calculation.

Divide each increase by the sum of test weights, multiply by $10^{15}$ and round down separately before adding to the old signed lower bound. The sum of floors is at most the floor of a sum.

### Grouping the profiles

Keep the [normalization of the earlier comparison](../next180Y/transfer.md#credit-from-the-physical-union). The digits of 10, 30, 60, 40 and 100 are 0 through 4 respectively, the children at 100 and 150 are 4 and 9, and $F=\lbrace 14,19,24\rbrace$. The two leaves at 250 and 750 are distinct since [750 has a private point](../parityY/README.md) and 250 divides 750. The following ordered pairs represent all possibilities for their effect on the union.

| Representatives | Condition | Multiplicity |
|---|---|---:|
| 14, 39 | Same child of $F$ | 60 |
| 14, 19 | Different children of $F$ | 150 |
| 14, 3 | One in $F$, the other on $C$ | 750 |
| 14, 0 | One in $F$, the other outside both | 2,550 |

Both leaves occur together in every cell used, so interchanging them preserves the count. Relabeling the three children of $F$, the five children of $C$ and the leaves within each of these children also preserves it, with the corresponding relabeling of 400 and 600. Every other child is already contained in the union of 10, 30, 60, 100 and 150 in both odd quarters. Thus each additional active child needs at most nine representatives, namely the eight children in $F$ or $C$ separately and one for the other seventeen. For a label inactive in the counted cells use one representative with multiplicity 25.

The [verifier](verify.py) computes $P,Q$ from the union before grouping equal pairs. It checks every implication above on the representatives. The [replay](replay.txt) uses 131 distinct pairs and 3,624 sign checks. On the stated scale the smallest positive lower bound is **70,515,979**, and the largest negative one is **−112,659,208**. For every entry the computed bound is positive exactly when $S$ exceeds the table value. A positive bound contradicts the required nonpositive margin for a cover. A negative bound leaves this test inconclusive.

The multiplicities in the replay count nominal choices of the two codes, four octants of 336, four quarters of 400, eight columns, two digits of 270, 3,510 ordered pairs of leaves and $25^2$ pairs of children. These are counts within the stated test. They do not measure the number of possible covers.

## Reproduction

After verifying the [signed comparisons](../next180Y/README.md#verification), run here with [the two external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the accelerators. Use `--cross` together with those flags for the Python comparison of altered mixed prices.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~

The [independent audit](audit.py) projects every ordered pair of distinct leaves onto its two children with multiplicity. For all 141 ordered projections and all 625 choices at 400 and 600 it counts the uncovered children and then the two individual leaves. This uses neither the four pair representatives nor the reduction of 25 children to nine. The [18 tables](audit.txt) of joint multiplicities agree exactly. Run here with `python3 -Bu audit.py`.
