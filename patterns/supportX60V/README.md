# The class at 270 is indispensable

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates of the single-digit theorem](../markLeftFV/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, 150 lies in the progression $R_0$ of 30 modulo 6 and 210 lies in the progression $R_1$ of 42.

**The class at 270 occurs and has a private point.** If odd it lies in $R_0$ or $R_1$.

**If 270 is even, 250 is odd and all fourteen moduli in the [support table](signed.txt) occur with the indicated placements and have private points.** In particular 630 lies in $R_0$ or $R_1$. Each row `m d r1 r2 ...` lists the allowed residues of $m$ modulo $d$ in **transformed coordinates after normalization**. This qualification matters for the finer restrictions at 240 and 576.

## Proof

When 250 is even or absent the result for 270 is [already known](../small250V/README.md). Hence suppose 250 is odd. By [the single-digit theorem](../markLeftFV/README.md) both 70 and 210 have the digit of 60 modulo 5. Consider absence of 270 and the case where 270 is even. These are both instances of [case X](../exterior60V/README.md#conditional-theorem).

Use [the comparison at 280 and 462](../markX60V/README.md#proof) and its conclusions. Use the same binary and ternary permutations. In particular $(q,i)$, the quarter of 88 and eighth of 112, ranges over $(0,0),(0,2),(1,0),(3,0)$ and the ninth $p$ of 378 is 0 or 1. The tag is `qXLBpiS`. Prescribe transformed residue 0 modulo 4 for 280 and residue 4 modulo 6 for 462. Keep the previous physical counts without further marks or deletion credits. Give 270 all odd transformed addresses for the initial maximum.

For each of the eight comparisons let $g$ be the exact demand minus all charges, including the initial maximum at 270. Let $f_m(r)$ denote the cumulative price in price units at address $r$ of label $m$, and $M_m$ its maximum over the initial addresses. The scale is $S=10^{16}$. A missing label has zero charge. In particular absence of 270 requires

```math
g+M_{270}/S\le 0.
```

This follows by retaining the same mixed price orders and omitting the absent term, as in [recovery of placements](../moreRightFV/README.md#recovering-placements). No individual count or mark here uses 270. In every comparison this expression is strictly positive. A [second calculation](replay.py) sets the price of 270 to zero on every test before forming the maxima, with the same result. This proves presence. Deleting a redundant 270 preserves the defining hypotheses, so 270 has a private point. An odd class outside $R_0$ and $R_1$ is covered by 6.

If 270 is even, each present label must satisfy

```math
g+(M_m-f_m(r))/S\le0
```

at its actual address. Compute these sets with exact gaps, ignoring 88 and 112 whose initial domains depend on the tag. Take the union of surviving addresses for each modulus over the eight comparisons. The verifier outputs the fourteen strict reductions using the least divisors describing those unions. It also checks $g+M_m/S>0$ for every listed modulus in **every** comparison. Thus each is present. For every listed modulus other than 270 the even-270 assumptions persist on removing that class. This proves privacy by the same removal argument.

## Verification

The [verifier](check.py) uses [four integer lists](weights.gz) for 1,298 tests counted with multiplicity. For the exclusion of absence at 270, the smallest normalized floor occurs in `0XLB00S` and equals 32750876849 in [fast mode](fast.txt) and 32750876850 in [signed mode](signed.txt), in units of $10^{-15}$. The [replay](replay.txt) recovers all eight signed floors with the price set to zero. The [audit](audit.py) checks [251,776 projected residues and 22,320 physical cells](audit.txt) with multiplicity. The [price check](review.py) performs [34,122 direct integrations on 66 clipped tests](review.txt).

Use [the external inputs and evaluators](../grouped40V/README.md#verification) in this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
for script in review replay
do
    python3 -B "$script.py" "$NOTE25" "$UPDATE" --signed | diff -u "$script.txt" -
done
~~~
