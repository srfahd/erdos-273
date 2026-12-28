# Joint rows of 180 and 270 and a second loss at 7

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and external estimates](../trim88/README.md#conditional-theorem). In word `0101000` the [placement F](../joint0003/README.md#joint-placements) is impossible on [geometry 555T](../columns1100/README.md#simultaneous-rows-and-columns). In this placement 150 is in region 0, and 100 and 250 are both on the large parity. We assign a missing member of this triple a nominal small destination. Thus all three are present in F.

Start with the [four outstanding assignments](../row270/README.md#further-restrictions-in-the-remaining-case). In the transformed coordinates put $q=\lfloor x/2\rfloor\bmod 4$. In both full large regions, 28 uses the even half of $q$ and 40 uses quarter 1. Both 60 and 100 use the odd half, with 60 in region 1. The quarter of 88 is 0 or 2. Interchanging those two quarters on the transformed even parity preserves every binary prefix partition and leaves odd prime coordinates intact. It fixes the restrictions just listed and the frame, whose fixed binary conditions of higher depth lie on the other parity. It preserves the half of 180. Hence we put 88 in quarter 0.

A three-digit code gives the region $f$ of 180, its half $s$ and a ternary position $t$. Number the nine rows inside each large region by $i=0,\ldots,8$, so an additional ternary digit specifies $i\bmod 3$. The single row of 270 in region 0 is row 0. For $f=0$ the third occupied by 180 either contains row 0 or misses it. Permuting the other two thirds gives $t=0,1$ respectively. For $f=1$ number the third of 180 by $t=0$ independently. These choices just index rows for the comparison. They require no assumption on the addresses of the remaining labels.

| Region and half of 180 | Certificates | Extra condition tested |
|---|---|---|
| 0, 0 | `000` and `001` | Both ternary positions |
| 0, 1 | `010` | Nested rows |
| 0, 1 | `011-N126` and `011-S1` | Disjoint rows, 126 outside or inside region 1 |
| 1, 0 | `100` | Separate regions |
| 1, 1 | `110-N126` and `110-S1` | 126 outside or inside region 1 |

If 126 is absent use `N126`. The suffix `S1` uses an actual class of modulus 126 in region 1. Its third is unrestricted.

## The physical lengths

All tests retain the [binary assignment and increment bounds](../quarter66/README.md). For a test of depth $l$ and address $u$ in region $z=0,1$, take the quarters satisfying $q\equiv u\bmod 2^{l-1}$. In thousandths the mandatory sum of singleton lengths at 5 on a quarter and row is

```math
A=208+240[z=0]+200[z=1,\ q\text{ odd}]+40[q\text{ odd}]+200[q=1]
 +200[z=f,\ q\equiv s\bmod 2,\ i\equiv t\bmod 3]+200[z=0,\ i=0].
```

The terms come from 10 and 250, then 30 and 150, then 60, 100, 40, 180 and 270. All occur as actual classes by the branch conditions and the [preceding deductions](../row270/README.md). Lengths count repetitions. Write $\gamma_p=1/(1-\delta_p)$ and $\alpha_p=1-\gamma_p/p$ for the caps of a test. Use

```math
H_5=\min(\alpha_5,\gamma_5(A/1000-\delta_5)_+).
```

As in the [loss comparison](../loss0100/README.md#a-sharper-comparison), the singleton measure may be cut back to mass at most $1-H_5$. When $A>1000$, use the zero measure. The untruncated singleton loss alone is then at least $1+\gamma_5(A/1000-1)$, and the remaining pair terms after the rank-zero discount are nonnegative. Hence we may subtract the integral of $\gamma_5(A/1000-1)_+$ from the upper cost, equivalently add it to demand. This is a fixed physical integral taken separately from the compression. Only `010` needs this correction, with $A=1088$ in quarter 1 of row 0 in region 0.

## A second discount from the pair flow

Use this refinement only in region 1 under `S1`. Let $j$ be the third of 126. The classes at 42, 28 and 126 give a lower bound independent of the value at 5 for the total length of individual restrictions at 7,

```math
 b_0=(1+[q\text{ even}]+[i\equiv j\bmod 3])/7,\qquad
 H_7=\min(\alpha_7,\gamma_7(b_0-\delta_7)_+).
```

Elsewhere take $H_7=0$. Fix coordinates 2, 3 and 5. Let $b$ be the full sum of lengths of individual restrictions at 7 at this point. In the [pair flow](../rederive339/README.md#pair-loss), enlarge the deleted set of rows at 7 to uniform length $\min(1,b)$, splitting cells on a finer grid if needed. This is possible since the union has at most that length. The scaled remaining width $L=\gamma_7(1-b)_+$ satisfies $1-L\le\gamma_7(b-\delta_7)$, so exactly the same cut inequality and upper bound on the loss hold. Truncation to total mass one preserves the density bounds.

For any cylinder $D$ of depth $k>0$ at 11, the total mass above $D$ is at most $\min(1,L)\gamma_{11}/11^k$. Use both the 11 marginal and the joint density integrated over the remaining rows. For the entire 11 axis the bound is $\min(1,L)$ by the 7 marginal and total mass. Both estimates have $\min(1,L)\le1-H_7$. Thus every cylinder rectangle has the product bound with

```math
v_0=1-H_7,\qquad v_h=\gamma_7/7^h\ (h>0),\qquad
w_0=1,\qquad w_k=\gamma_{11}/11^k\ (k>0).
```

These sequences are nonincreasing. The [insertion proof](../high389/README.md#two-low-coordinates) therefore still applies. A uniform rank larger than $v_0$ activates no labels and the high functional vanishes there. The change removes $H_7$ from the mass of rank zero at 7. Since the bound is independent of 5 we may then apply the singleton compression, removing $H_5$ from the mass of rank zero at 5. The listed mixed costs still use the original pair loss and only the discount at 5.

## From physical positions to prices

For the high cost fix the indicators $c,d$ of positive rank at 5 and 7 respectively. Multiply the ordinary reference coefficient by the compressed value of

```math
 W=(1-[c=0]H_5/\alpha_5)(1-[d=0]H_7/\alpha_7).
```

If a denominator vanishes use factor one on the zero-mass cell. The product is formed **before** sorting. For each fixed set of remaining ranks the functional is increasing and supermodular. A nonnegative weight is a sum of multiples of its level sets. Applying the [initial interval bound](../loss0100/README.md#sorting-the-discount) to each such set as an extra input puts larger weights on inner ranks.

In each row sort the eligible quarter weights in decreasing order. The first entry goes to binary ranks at least 3. At depth at most 2 the second goes to rank 2. At depth 1 average the last two for rank 1, where the compressed active labels are identical. Now sort the nine row values of each binary rank in decreasing order. The first three coincide. Indeed in region 0 at least five rows avoid the two additional restrictions, and in region 1 the values depend only on the third. Use the maximum on ternary ranks at least 2 and the mean of the last six on rank 1. Take separate maxima over $j=0,1,2$ before applying the binary increment bound.

For mixed prices do the same with $H_5$ sorted **increasingly**, subtracting the resulting discounts times the increments at rank zero of 5. For a pure label of binary valuation $a$ average the largest $2^{3-\max(l,\min(a,3))}$ entries of $(1-H_5)(1-H_7)$ in each row. This bounds the mean on its compatible cylinder. Use the row mean if $9\nmid m$ and the largest row value otherwise, then maximize over $j$. For unlisted groups prime to 5 use the minimum discount at 5 alone. The small regions use their original prices.

## Verification

The [integer calculation](replay.txt) and the [independent calculation](confirm.txt) give minima 823450385 and 823450386 in units of $10^{-15}$ in `011-S1`. The eight certificates contain 1,060 tests, 1,123 shape inequalities, 1,748 increment inequalities and 852 signed coefficients. All margins are strictly positive. Together with the preceding exclusions this exhausts `555T F` for `0101000`.

Use the [two external directories](../choice389/README.md#replay) and run in this directory. The first command accepts `--fast` after both paths for the optional Note 25 integer helper.

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE"
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
~~~
