# Thirty-nine simultaneous restrictions if 250 is even or absent

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses of the comparison at five moduli](../small250V/README.md#conditional-theorem). Thus in word `0100100`, geometry `555T` and orientation `111`, 150 lies in the progression $R_0$ of 30 modulo 6, 210 lies in the progression $R_1$ of 42 and 250 has even residue or is absent. Write $H$ for the half of 28.

**The class at 88 avoids quarter 1 of 40. Both 280 and 336 occur on $H$, with 336 in $R_1$. All 39 moduli in the [support table](support.txt) must occur with the indicated placements and have private points.** The table includes 280 and 336 and uses transformed coordinates in the normalization below.

By [the preceding theorem](../small250V/README.md), 270 is active in one of the two progressions. Take the four cases B, C, D and F. Use the specified 112, 240, 330 and 378, together with the previously proved parity of 280 and 420. The narrowing in this note does not assume [the separate half restriction at 420](../quarter420DV/README.md).

## The additional event in region 1

Assume 70 and 210 share the digit of 60, that 250 is absent or even, and that 330 and 378 lie in $R_1$. Use the [small-250 comparison](../small280V/README.md#cases-and-individual-counts) with 112 on the half of 28. Here the original residues of 240, 280 and 420 are odd. Use these placements in the allowed address sets and keep the clipping in quarter 1 of $R_0$. No assertion about a small 280 is used.

Exchange quarters 0 and 2, transporting the finer positions together. When 88 is in one of these quarters, send its quarter to 0. Put 112 on eighth 0 or 2 by exchanging the two eighths inside the selected quarter. When 88 is in quarter 1 or 3, send 112 to eighth 0 instead. These transformations fix the quarters of 40 and preserve the half of 28. The fourth character in each tag gives the normalized eighth of 112.

On $R_1$ mark 330 at 11 in the full physical list. Use the [joint event argument](../newLeftFV/README.md#the-mark-at-11) independently of the position of 270. No shortening at 5 from an excluded lift is used. Write $a/1000,b/7,c/11$ for the compulsory individual lengths on the three axes before marking. We have $a\le640$, $b+2\le6$ and $c+1\le10$. Let $v_s=1/(s(1-\delta_s))$ and $d=1000\delta_5$. The event at 7 for the common digit has width

```math
T=\frac{200-\min(160,(d-a)_+)}{1000-d}.
```

The event at 11 has width $v_5$ and is never suppressed. These are comparison widths. The enlarged event construction bounds the complements by $U-T$ and $U-v_5$, respectively, with $U=1-H_5(a/1000)\ge v_5$. For pure terms put

```math
X=U,\qquad Y_j=1-H_7((b+j)/7),\qquad Z_j=1-H_{11}((c+j)/11).
```

The upper bound is

```math
(X-v_5)Y_0Z_0+(v_5-T)Y_0Z_1+TY_2Z_1 .
```

Indeed this is the bound obtained by nesting the shorter event inside the longer in the [expansion of the two marks](../six/events.md#high-and-pure-bounds). It requires no relationship between the digit of 330 and that of 70. At zero rank of 5 in the high comparison replace $X$ by $U-v_5$. At zero rank of 7 subtract $v_7$ from both $Y_j$, and at positive rank replace both by 1. Treat $Z_j$ similarly. Take the positive part of the full expression before dividing by the product of $1-v_s$ over the zero ranks. At positive rank of 5 keep the old separate factors. The mixed prices do not change and no mixed intersection credit is taken.

## Deductions from the margins

In each `1` row the sum of the base and credit columns is strictly positive in both modes, even before adding any gains. The smallest such sum is 7805938243 in fast mode. This excludes quarter 1 of 88. In all other rows use [the simultaneous inequality](../fiveFV/README.md#one-inequality) for 280 and 336. For 280 the permitted addresses were already even, and the violation has residue 2 modulo 4. For 336 the required address is 4 modulo 12. Both complementary maxima give positive margins after adding back the credit.

Now apply [the recovery of individual placements](../moreRightFV/README.md#recovering-placements) to every price vector for each of the twelve remaining tags. Use the exact unrounded margin including the credit before any gains. Take the union of the surviving addresses over the twelve tags, omitting 88, 112 and 270 whose initial domains depend on the tag. The [calculation](support.py) checks for each listed modulus that zero contribution is impossible in **every** tag. A missing class would give such a contribution. Deleting a redundant class would preserve the hypotheses, so each has a private point. The divisor in each row is the least divisor of the address modulus describing this union.

For quarter 0 of 88 in cases B, C and F the same calculation also gives two narrower sets. The transformed residue of 240 modulo 24 belongs to $`\lbrace0,6,10,12,22\rbrace`$, and that of 420 modulo 12 belongs to $`\lbrace0,10\rbrace`$.

## Verification

The [verifier](check.py) uses [twelve lists](weights.gz) with 1,927 regional tests over sixteen comparisons. The smallest margin after the lesser gain is 19659618033 in units of $10^{-15}$ in [fast mode](fast.txt) and [signed mode](signed.txt), at `0DS2`. The [audit](audit.py) checks [503,552 projections and 44,190 cells](audit.txt) with multiplicity. A [literal integration](review.py) checks [25,850 prices](review.txt) over the clipped tests. The [full residue calculation](residues.py) recovers [9,856 cumulative prices](residues.txt). The [separate replays](split.py) check [32 violations](split.txt).

Use [the external files and evaluators](../grouped40V/README.md#verification) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
for script in review residues split support
do
    python3 -B "$script.py" "$NOTE25" "$UPDATE" --signed | diff -u "$script.txt" -
done
~~~
