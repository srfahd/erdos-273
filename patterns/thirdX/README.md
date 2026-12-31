# The two pairs in the progression of 42 occupy different thirds

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the twelve-pair frame](../trim88/README.md#conditional-theorem) and [Pérez's external estimates](../high389/README.md). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression of 30 modulo 6 and 210 in the progression of 42. Suppose 270 has even residue.

**The four classes at 126, 378, 198 and 396 lie in the progression of 42. Their residues satisfy**

```math
a_{126}\equiv a_{378}\not\equiv a_{198}\equiv a_{396}\pmod 9.
```

Here the two pairs also differ internally modulo 7 and 11 respectively. All four classes are therefore pairwise disjoint. In particular the [exchange bounds for seven labels](../ninthX/exchangeX.md) apply without a further assumption on the thirds.

## Proof

Use [the two equalities](../ninthX/README.md). Suppose all four classes occupy the same third in the progression $R_1$ of 42. Normalize it to 0 and the ninth of 378 to 0 as in [the placement of 270](../outsideX/README.md). Use all the address restrictions of that argument with 270 now in region 5, 540 outside region 3 and [336 at 4 modulo 12](../half336X/README.md) in transformed coordinates. Leave 336 unmarked in the physical counts.

The quarter $q$ of 88 and eighth $i$ of 112 take the normalized values $(0,0),(0,2),(3,0)$. Write $h$ for the half of 396. Let $H$ and $K$ denote the halves of 28 and 60 respectively, numbered 0 and 1. In the [support table](../supportX60V/signed.txt) the allowed residues for 180 are 0, 4 and 5 modulo 6. A private point in region 5 must be 3 modulo 4 by [the free grid](../gridDV/README.md#the-small-parity). The resulting cases are exhaustive.

| Symbol | Position of 180 | Transformed address modulo 12 | Physical mark |
|---|---|---:|---|
| D | Progression of 30 on $H$ | 0 | Third 0 |
| R | Progression of 30 on $K$ | 6 | None |
| A | Region 5 | 11 | None |
| E | Progression of 42 on $H$ | 4 | Each third in turn |
| F | Progression of 42 on $K$ | 10 | Each third in turn |

In D we may permute the thirds of the progression of 30, since no other prescribed position distinguishes them. In E and F we test all three possibilities without permuting the common third. In some comparisons C collects every possibility except D, leaving 180 unmarked and retaining even the redundant address 5 modulo 12 in its price maximum.

The tags `qXLihdsu` use $d$ from the table or C. The last digit $u$ is the third of a marked 180, and 0 otherwise. For $s$ use U with 352 unrestricted. Only when $(q,i,h)=(3,0,1)$ in D or A, distinguish N and I as in [the split at 352](../outsideX/README.md#the-first-exclusion). N excludes the quarter of 88 at 352. I puts 352 in sixteenth 3, using the same sibling permutations. The restriction on 336 is constant on these siblings.

| $(q,i,h)$ | Alternatives for $d,s$ | Lists | Comparisons |
|---|---|---:|---:|
| $(0,0,0),(3,0,0)$ | CU, DU | 4 | 4 |
| $(0,0,1),(0,2,0),(0,2,1)$ | DU, RU, AU, EU, FU | 15 | 27 |
| $(3,0,1)$ | DN, DI, AN, AI, RU, EU, FU | 7 | 11 |

## Counting the fifth individual condition at 7

In the two large regions use binary sixteenth $t$ and ternary ninth $j$. For D, E or F increase the individual length at 5 by 200 thousandths in the indicated region and half on $j\equiv u\bmod 3$. The length is at most 648 thousandths where this mark is added. In D the mark is disjoint from the [clipped quarter](../small280V/README.md#clipping-on-quarter-1-of-region-0). In E and F recompute the mixed bands with the new lengths for each $u$. In I retain the count of 352 on its sixteenth in both large regions.

In $R_1$ retain all five individual conditions at 7 when they meet. Before marking 70, 210 and 330, the counts in this region are

```math
\begin{aligned}
b&=1+[t\equiv0\bmod2]+[t\equiv i\bmod8]+[j\equiv0\bmod3]+[j=0],\\[2pt]
c&=2+[t\equiv q\bmod4]+[j\equiv0\bmod3](1+[t\equiv h\bmod2])+[s=\mathrm{I}][t=3].
\end{aligned}
```

The [mixed intersection saving](../end3FS0/README.md#a-mixed-intersection-saving-in-region-1) still uses **both** marks at 7. Indeed $b\le5$ and $c\le6$. The [intersection argument](../six/events.md#mixed-intersection-term) uses the untruncated positive part, so the increment $B_2-B_0$ includes the case $b+2=7$. In the notation there the saving is

```math
C_0\big(UB_0+w_1(B_2-B_0)\big)+B_0v_5(C_1-C_0).
```

Here $U\ge v_5$ since the individual length in this region never exceeds 648 thousandths. At high and pure terms use [the effective multiplicity](../markRightFV/README.md#additional-marks-at-7-and-11) $g=\min(2,6-b)$ on the first event, with no extra marks at 7. Thus for $b=5$ only one increment is used in those terms. Apply the [rectangle of 462](../charge462V/README.md#reducing-the-selected-mass) with this same effective multiplicity. There is no change to the mixed price order or grouping.

All 42 comparisons give strictly positive margins. This excludes the common third.

## Verification

The [verifier](check.py) uses [26 integer lists](weights.gz) and 5,849 regional tests counted with multiplicity. In eighteen comparisons the base margin is negative. The smallest final floor in units of $10^{-15}$ occurs at `0XL21DU0` and equals 1125566573 in both [fast](fast.txt) and [signed](signed.txt) arithmetic.

The [independent audit](audit.py) checks [1,321,824 address projections and 101,142 physical cells](audit.txt) and integrates the intersection saving directly. The [price check](review.py) integrates [30,503 prices on 59 distinct clipped tests](review.txt). All upward differences from the direct ceiling are at most one unit.

After reproducing [the supporting table](../supportX60V/README.md#verification) use [the external inputs and evaluators](../grouped40V/README.md#verification) in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
