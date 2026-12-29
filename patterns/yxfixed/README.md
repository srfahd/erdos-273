# The ninth of 270 and six restrictions in YX

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0101100` and [geometry `555T`](../loss0100/README.md#geometry). Let $R_0,R_1$ be the original progressions modulo 6 containing 30 and 42. Suppose 420 differs from 70 modulo 5, 198 lies in $R_1$ and 270 lies outside $R_0$ or is absent. This is [case YX](../limits420/README.md).

**The classes at 270, 330, 396, 462 and 378 must all occur in $R_1$. The residue at 112 must agree with 28 modulo 4.**

## Proof

Use [the exceptional half and the union comparison](../join420R1/README.md). Thus 420 occupies region 1 with even $q$ in transformed coordinates. The two large regions each have 81 full rows. For the physical inputs start with trial E there. In the address comparison require 198 in region 1 and exclude 270 in region 0. No extra physical length from 198 is used.

In file `270` exclude region 1 at 270 as well. This allows absence through a small location. The positive margin forces 270 into region 1. In that region put 126 on the first third. Up to permutation of the other two thirds and permutations of ninths within thirds, the ninth of 270 can be $y=0$ or $1$ according as it is in the third of 126 or outside. There are no further ternary address conditions within the region. All labels divisible by 3 occupy only one region each. This normalization preserves the congruence partitions in both regions.

For each $y$, in order, exclude region 1 for 330, 396, 462 and 378, then exclude the large parity for 112. Each such comparison retains the locations forced in preceding steps. The suffix of the weight file is $y$. Finally file `H0` or `H1` for the corresponding ninth assumes 112 in the odd half of $q$ on the large parity. Every comparison gives a positive margin, contradicting the nonpositive comparison required of a cover. This proves the claimed locations.

## Physical terms and compression

Once 270 has been placed, for the remaining twelve comparisons increase the compulsory length at 5 by $1/5$ precisely on its ninth in region 1. Thus in region 1 with $j$ the physical ninth the compulsory lengths at 5, 7 and 11 are given by

```math
\begin{aligned}
1000a &= 208+240[q\text{ odd}]+200[q\bmod 4=1]+200[j=y],\\[1pt]
7b &= 1+[q\text{ even}]+[3\mid j],\qquad 11c=2.
\end{aligned}
```

As in [the joint width calculation](../caseB555T/README.md#joint-width-at-5-and-7), use the common outside bound $d_* v_5$ for either digit at 100. Keep the capped discount at 5, even where $1000a=848$. Leave region 0 unchanged. The additional placements in the conclusion other than 270 are used only in the address comparison. There is no separate mixed intersection credit.

Use the [ordinary ninth comparison](../ninth555T/README.md#compression-and-verification) with one change in the mixed bounds. In tests wholly within the half of 28 in region 1, use the union of 70 and 420 with 210 in its usual order as in trial E. Here $1000a=208+200[j=y]$ throughout the test in each ninth. Thus the mass bound $U=1-H_5(a)$ is constant along the binary direction but may be smaller on one ninth. With $v=\gamma_5/5$ and $T=\min(U,2v)$ use the rank-zero coefficients $T-v$ and $U-T$. Both are nonnegative, nondecreasing in $U$, and constant on the eight other ninths.

Sort the two coefficients separately using [the union argument with one exceptional ninth](../frontier70L/README.md#conditional-result-with-distinct-digits). On the inner 27 rows take the largest value and on the outer 54 rows the mean of the six smallest. For each coefficient the three largest values agree. This handles every prefix in the ternary compression. The first coefficient is represented by a discount $1-T$ and the second by an added width $U-T$. Binary ranks outside the test receive zero input. All other tests retain the usual price calculation. In particular 210 remains a separate target on the common digit of 70 and 210.

## Verification

The [verifier](check.py) uses 13 files of multipliers, with 1,452 regional tests and 105 union tests. The [audit](audit.txt) enumerates 25,344 nominal placements of the six labels after normalizing 126. The 36 passing the location requirements consist of nine possible ninths of 270 and four possible eighths of 112. It also recomputes 16,434 physical cells and the union coefficients and checks 104 address projections. The [fast](fast.txt) and [signed](signed.txt) minima in units of $10^{-15}$ are 1058926071 and 1058926074 in `378-0`.

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay), then run here with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
