# Simultaneous thirds for 126, 180, 198, 378 and 396

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and external estimates](../trim88/README.md#conditional-theorem). Take `0100103`, [placement F1](../locate210/README.md), [geometry 333T](../columns1100/README.md#the-column-comparison) and [orientation 111](../quarters1103/octaves.md#scope). Thus 150 is in the progression $R_0$ of 30 modulo 6, 210 in the progression $R_1$ of 42, and 100 and 250 have odd residues. The classes at 40, 60 and 100 agree modulo 4 and 28 is in the opposite half.

Suppose further that these classes are present with the stated positions.

* 270 belongs to $R_0$ and 198 to $R_1$.
* 240 belongs to $R_0$, agrees with 40 modulo 4 and differs from 40 modulo 8.
* 180 belongs to $R_1$ and agrees with 40 modulo 4.

**No such cover exists, regardless of the positions of 126, 180 and 198 modulo 9 within $R_1$, of 378 modulo 27, or of 396 modulo 36.** The conclusion does not require either 378 or 396 to be present. The assumptions on 180, 198, 240 and 270 are local to this theorem. The comparison does not exhaust `F1`.

## Normalization and exhaustion

Use the [transformed coordinates](../routes389/README.md#proof) of the twelve-pair comparison. In either large region let $q=\lfloor x/2\rfloor\bmod8$ and $j=\lfloor x/3\rfloor\bmod9$. The second ternary digit is $j\bmod3$. Region 0 has 30 and 60, region 1 has 42, 66 and [126](../force126/README.md). Place 28 on the even half of $q$, 40 in quarter 1, 240 in eighth 3, 270 in row $j=0$ of region 0 and 180 in third 0 of region 1. This uses binary digit permutations within prefixes and ternary permutations below the first digit in each region. They preserve all relevant congruence partitions. In particular swapping 3 and 7 does not move the quarter of 40.

Write $i,k$ for the thirds of 126 and 198 in region 1. Permuting 1 and 2 gives the five representatives in the table. Whenever 112 is on the large parity with even $q$, put it at $q=0$ by permuting binary digits within the half of 28. For odd $q$, the choices are 1, 3 and 7 up to swapping 1 and 5. An absent 112 may be assigned the small parity. Discounts based on a specific large eighth of 112 are used only for a class actually there.

| $ik$ | Comparisons |
|---|---|
| 00 | `same00` uses no restriction on 112 |
| 01, 10, 11 | `pair` followed by the two digits and `-0` for 112 in the half of 28, `-1` otherwise |
| 12 | Joint comparison below |

### Three distinct thirds

If 378 or 396 is outside region 1, including absence, use `outside378` or `outside396` respectively. Both remaining classes now have actual positions in region 1.

Use the [common column splitting](../arms389/README.md#geometry-with-one-common-address-for-256) in the two small regions. Write $A,B$ for columns 3 and 7 modulo 8 respectively. At modulus 243 the horizontal deletions 108, 162 and 486 remove at most thirteen rows in region 3. Retain fourteen broad and twenty-seven narrow rows, trimming broad rows to narrow ones as necessary. Region 5 retains fifty-four broad rows. Before column deletions, the widths in $A,B$ modulo 256 are 16 and 32 in a broad row, 16 and 0 in a narrow row.

Charge 256 one column in the same part in both regions, and 96 and 192 eight and four columns in region 5 in their respective parts. Arbitrarily trim any unused debits. On a narrow row only the debit in $A$ matters. Let $\alpha=16-[256\text{ in }A]$ and $\beta=\alpha-8[96\text{ in }A]-4[192\text{ in }A]$. Thus the widths are

| Rows | $A$ | $B$ |
|---|---:|---:|
| Region 3 broad | $\alpha$ | $47-\alpha$ |
| Region 3 narrow | $\alpha$ | 0 |
| Region 5 broad | $\beta$ | $35-\beta$ |

Seven files named by these two widths cover all choices except $(15,3)$. For that pair, `112-8` covers a small or missing 112 and `112-1`, `112-3` and `112-7` cover the odd eighths. We are left with $q=0$ for 112. Use `88-A` when 88 meets part $A$. An absent 88 or a class missing both parts may also be placed there for charging. Otherwise 88 meets $B$.

Write $r$ for the third of 378. Its row can be put at $j=r$ by permuting the third ternary digit within that third. This fixes 126, 180, 198 and 396. Write $s=3(q\bmod2)+(j\bmod3)$ for the address of 396. Use `joint-08` or `joint-28` when $r=0$ or $2$, with 396 free. When $r=1$, use `joint-10` through `joint-15` according to $s$. This covers all six positions of 396 in the third comparison. The full splitting uses 22 certificates for pattern 12.

As a second check, `fast12` covers the last joint split without restricting either 378 or 396, using additional binary subregions. It can replace both `outside` files and all eight `joint` files since none of the preceding width, 112 or 88 comparisons needs the locations of 378 and 396.

## Physical discounts

Use the [singleton and pair construction](../rederive339/README.md#3-derivation-of-the-low-prices). At a physical point in a large region $z$ the compulsory singleton length at 5 in thousandths is

```math
 L=208+40[q\text{ odd}]+200[q\equiv1\bmod4]
    +[z=0](240+200[q\text{ odd}]+200[j=0]+200[q=3])
    +200[z=1,\ q\text{ odd},\ j\equiv0\bmod3].
```

These terms are from 10 and 250, 100, 40, then 30 and 150, 60, 270, 240 and finally 180. Let $b,c$ be compulsory lengths at 7 and 11 independent of the coordinate at 5. In region 1 use

```math
 7b=1+[q\text{ even}]+[j\equiv i\bmod3]+[112\text{ at }q]+[378\text{ at }j],
```
```math
 11c=2+[j\equiv k\bmod3]+[396\text{ at this half and third}].
```

These come from 42, 28, 126, 112, 378 and from 22, 66, 198, 396. In region 0 take $11c=1$ from 22 and $7b=[q\text{ even}]+[112\text{ at }q]$ or the weaker value zero. Only include a term for 112, 378 or 396 when its indicated location is fixed. The verifier's four position codes for 112 outside the eight actual eighths are 8 for small, 9 for unrestricted without the region 0 discount at 7, 10 for unrestricted with 28 counted there, and 11 for outside the half of 28. The small regions use their original prices.

### Three simultaneous discounts

For cap $\delta_p$ write $\gamma_p=1/(1-\delta_p)$ and $\alpha_p=1-\gamma_p/p$. Set

```math
 H_p=\min(\alpha_p,\gamma_p(w_p-\delta_p)_+),\qquad (w_5,w_7,w_{11})=(L/1000,b,c).
```

Use the [rank-zero saving at 5](../loss0100/README.md#a-sharper-comparison). In the [pair flow](../rows180/README.md#a-second-discount-from-the-pair-flow), enlarge **both** one-coordinate deletions to their respective sums of lengths capped at one. This can only discard more points, and the proof by cuts still applies to these lengths. The two remaining scaled widths $U,V$ satisfy $\min(1,U)\le1-H_7$ and $\min(1,V)\le1-H_{11}$.

On a rectangle with positive depths in both coordinates use the original joint density bound. With just one positive depth use the minimum of the marginal bound and the joint density integrated over the other surviving coordinate. For the whole rectangle use the minimum of $1,U,V,UV$, equal to $\min(1,U)\min(1,V)$. Hence the two rank-zero mass bounds can be used together. They are at least the respective first positive cylinder bounds. Apply [rank insertion](../high389/README.md#two-low-coordinates) and then the singleton comparison at 5. For high charges with positive-rank indicators $e_p$, multiply ordinary coefficients by the compressed value of

```math
 W=\prod_{p:e_p=0}(1-H_p/\alpha_p).
```

Take factor one on a zero-mass cell when $\alpha_p=0$. Pure labels have survival bound $\prod_p(1-H_p)$. The listed mixed costs use just $H_5$ and the ordinary pair loss. Unlisted groups prime to 5 use the least $H_5$ in the test. This makes no subtraction from the pair loss based on the extra two discounts.

### Weighted overlap in region 0

Use the [truncated correction](../quarters1103/octaves.md#how-much-can-enter-a-certificate) with $u=\min(O,(L/1000-4/5)_+)$ for physical overlap $O$. In thousandths, the excess at $(q,j)=(1,0),(5,0),(3,0)$ is 88 each. The corresponding credit can be increased jointly. Let $P_q$ sum $v/(432(1000-d))$ over ordinary region 0 tests containing eighth $q$, where $v$ is test weight and $d=1000\delta_5$. Each physical cell has absolute measure $1/432$. Add to demand

```math
 88(P_1+P_5+P_3)+\min(112(P_1+P_5),88P_7).
```

Indeed if two of 10, 30, 40, 60, 270 have the same first digit at 5, at least 200 is lost on both $(1,0)$ and $(5,0)$, giving the first option. Otherwise all five digits occur. Of the 88 from 100, 150 and 250, let $a$ be the amount on the digit of 40. It is lost in each of the other eight rows of eighths 1 and 5. The remaining $88-a$ is lost at $(7,0)$. At these positions $L=888$, so these credits fit under the truncation. Their sum is at least the indicated minimum by linearity in $a$. The correction is taken once after weighting, separately from the compressed prices.

## Tests and verification

In each large region use binary tests to depth four. At a fixed quarter of region 1 an optional last address from 0 to 5 denotes one of the six proper nonempty subsets of the three thirds, in singleton and complement pairs. In region 0 address 6 retains all rows except $j=0$, leaving 72 rows of 81. **Omit the price of 270 and the overlap correction on that test.** The other prices may still use the full mixed order by increasing differences. All three second ternary digits still occur. Every listed label pays on compatible tests at a common address modulo $\gcd(144,m)$, with the [uniform completion rule for unlisted labels](../arms389/README.md#elimination-and-low-labels).

Form each product $W$ before sorting. On each row put the largest values on the inner binary ranks by the [level-set argument](../rows180/README.md#from-physical-positions-to-prices). The binary strips have sizes 1, 1, 2, 4 from inside out, stopping at the width of the test. Sort the resulting values by ternary row. Bound the innermost three ninths by their maximum, even when unequal, and use the mean of the remaining entries for rank one. For the mixed discount sort in the opposite order. The three least values coincide, since only one ninth of region 0 or a whole third of region 1 can have extra length at 5. Pure labels use the mean of the largest surviving weights over their binary width, then the largest row mean if divisible by 9 or the average otherwise.

Use [three increments for all six subsets](../arms389/README.md#six-subsets-with-the-same-three-increments) separately in each binary test. For a terminal cell let $A$ be the total coefficient on subset baselines and $M$ the largest total on any single digit. Since $0\le M\le A$, substitution of the binary bounds at the two ternary levels has nonnegative coefficients $A-M,M$. After substitution one may increase $M$ to the maximum with the additional signed `t` candidate, by monotonicity of the binary bound in the ternary rank. For small regions [the two-part increment rule](../arms389/README.md#prices-in-the-small-regions) uses rank two as baseline. Order increments by exact binary depth and within depth by part. Assign labels missing both parts to either one consistently. Each extra depth adds nonnegative increments increasing in ternary rank, so the binary bound itself has nonnegative mixed difference. This permits terminal refinement on that bound before pooling depths at least four.

The [exact replay](replay.txt) uses 30 certificates containing 5,114 tests. The smallest margin in units of $10^{-15}$ is 528844149. The [audit](audit.txt) enumerates 272,160 physical choices, including nine possible rows for 378 and one outside option, six addresses for 396 and one outside option. The [distinct first digits of 10, 30 and 60](../quarters1103/README.md#private-residues) allow their normalization to 0, 1 and 2. The audit checks both ways of finishing the distinct-third case and enumerates 15,625 digit assignments for the overlap inequality.

Use the [external inputs](../choice389/README.md#replay). The first command accepts `--fast` after the worker count for the [independent integer accelerator](../loss0100/FAST.md).

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py
~~~
