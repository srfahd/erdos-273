# Locating 378 and separating 768 from 576 and 1152

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the same hypotheses as for the three simultaneous destinations](next.md#conditional-theorem). In particular this is `333D-1010Y` with 432 on narrow rows of region 3 and 576 in region 5. The results here allow all thirteen triples in that theorem.

**The class of 378 has a private point in region 1.** Each label in the table also has a private point, and its location must belong to the indicated set. L means the large parity, S the small parity. A string of digits gives the allowed regions.

| Locations | Labels |
|---|---|
| 01 | 180, 240, 420, 630, 660, 750, 810, 990, 1050, 1470 |
| 015 | 330, 600, 672, 882, 1320 |
| 15 | 336 |
| 135 | 396, 756, 1008 |
| 0135 | 462, 540, 1200, 1620, 1800, 2016, 2160, 2310 |
| L | 280, 490, 700 |
| LS | 196, 400, 616, 640, 880 |

Use the [normalization of 112](../t355/aligned/README.md#address-of-112), with $x=2q$ on the large parity. In region 1 the following further restrictions hold.

* **180 requires odd $q$.**
* 336 cannot have $q=1\bmod4$, the quarter of 40.
* An even $q$ at 240 requires the [H1 branch](README.md#split-in-1010y) with 352 on the small parity.

In either small region a class at 768 or 1152 has at least **28 distinct private residues** modulo $N=62208$. For 1296 the lower bound is **22**. In particular **768 is disjoint from both 576 and 1152**.

## The first comparison at 378

Start with the eight [comparisons on the profile](next.md#repricing-the-three-classes), leaving 768, 1152 and 1296 unrestricted. Let $b$ be the lower bound for the signed normalized margin on the scale $10^{15}$. For a low label $m$ whose address is free, let $P_m(r)$ be its charge at residue $r$ modulo $\gcd(24,m)$, summed over all compatible tests with their weights, divided by the total test weight and put on the same scale. The [verifier](companions.py) reads the actual low charges immediately before the final address maximization.

The lower bound when $r$ is restricted to a set $D$ is

```math
 b+\left\lfloor \max_r P_m(r)-\max_{r\in D}P_m(r)\right\rfloor .
```

For absence replace the second maximum by zero. The charge is nonnegative. At 378 take the three other regions for $D$, using the region map $3(r\bmod 2)+(r\bmod 3)$. The minimum over the eight comparisons is 79,905,498,286. The other two residues modulo 6 meet only progressions already covered by the frame. If the class were redundant, removing it would preserve the hypotheses. Thus 378 has a private point in region 1.

## The second comparison

Repeat these eight comparisons with two changes in the high and pure bounds of region 1 only. Use [the physical singleton lengths](../digit210/README.md#the-physical-lengths) with 112 at $q=0\bmod8$. Write $y$ for a ternary ninth of this region, taking 126 in $y=0\bmod3$. Since $378=2\cdot27\cdot7$, it is active at 7 on one ninth $t$, independently of $q$. Use the following sum of individual lengths at 7.

```math
 7b_7=1+[y\equiv0\bmod3]+[q\text{ even}]+[q\equiv0\bmod8]+[y=t].
```

On the common digit $G$ at 5 add $2/7$ as usual for 70 and 210. This uses the [capped widths](../full331/README.md#an-additional-discount-off-the-common-digit), allowing repeated digits. The mass outside $G$ on the 5-axis has the previous upper bound with $d$ replaced by

```math
 3-[q\equiv1\bmod4]-\tfrac15[q\equiv3\bmod4].
```

Indeed [100 differs from 10](../force100/README.md) modulo 5 and [also differs from $G$](../mark100/README.md). In quarter 3 it excludes an additional child modulo 25 outside $G$, leaving at most 14 children. In quarter 1 count only 10 and 40. The resulting bound on the outside width is still at least $\gamma_5/5$, so the positive ranks retain their old widths.

Compute the [two layers](../full331/audit.py) before binary and ternary sorting, using every value of $t$. Both large regions keep all 81 rows. Each ninth comprises nine identical rows, so after binary sorting the outer ternary average for high terms uses the six smallest ninth values. Maximize each coefficient over $t$. Leave the mixed and unlisted prices unchanged.

Now use the single-label comparison above for each entry of the table. These labels are unrestricted in the original address maximization. Each absence comparison is positive. Removal of any one redundant class leaves the other placements and the conditions at 5 in force, proving necessity. For labels prime to 3 restrict just the parity, keeping one address across the compatible regions. For the further restrictions in region 1 use $r=4\bmod6$ with $r=0\bmod4$ for even $q$ at 180 and 240, or $r=2\bmod8$ for quarter 1 at 336.

## Private residues and exchanges

Suppose $m$ is 768, 1152 or 1296 in a small region $z$. Remove its pure charge and pay for the projection of its private points as in the [exception argument](README.md#charging-each-label-separately). The price per projected residue is at most $c_z=10^{15}W_z/(NW)$, where $W_z$ is the total test weight in this region and $W$ the total weight. Hence the number of projected residues is at least

```math
 \left\lceil\frac{b+\max_r P_m(r)}{c_z}\right\rceil .
```

This gives the stated bounds. The [thirteen triples](next.md) show that 768 and 1152 can occupy the same region only in region 5. The class of 576 is already there. In region 5 a 768 occupies one column on at most 54 rows outside the frame. An intersection with 576 or 1152 covers that column on a full block of 27 rows, since the column congruences at these labels are modulo 64 and 128 respectively and each occupies one block modulo 9. Their block must be nonempty by their private points. This leaves at most 27 private residues for 768, a contradiction.

There is also a consequence for 378. If 756 lies outside region 1, the private points of 378 must occupy both lifts modulo 756. Otherwise put 756 on their sole lift and extend the old 756 to the class of 378 containing it. The original classes are disjoint by region. Every other point of the old 378 is covered by an unchanged class. The new cover preserves the hypotheses and puts 378 outside region 1, contradicting the first comparison.

## Verification

The [replay](companions.txt) uses the eight vectors twice, each pass with 1,018 regional tests including 379 double events. The verifier checks 139 sets of ordinary widths and computes 67 sets of refined widths. The second pass leaves 44 of the 512 combinations of branch, parity string and triple with nonpositive bound. Their union still contains all thirteen triples. The three further restrictions in region 1 have minimum margins 6,941,166,254, 2,261,968,183 and 4,358,066,393 in the order stated.

Use [the external inputs](../choice389/README.md#replay) and run from this directory. The optional flags `--fast --paired` enable the integer accelerators. Add `--cross` to check the shortened prices in Python.

~~~sh
python3 -Bu companions.py "$NOTE25" "$UPDATE"
~~~
