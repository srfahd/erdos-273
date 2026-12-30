# Excluding the two sets 012 in orientations 101 and 111

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the hypotheses for two sets `012`](../powerPair/README.md#conditional-theorem). In particular the geometry is `555T`, orientation `101` or `111`, 150 is in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42. Write $H_0$ for quarters 0 and 2, the half of 28, and $H_1$ for quarters 1 and 3.

**These hypotheses are incompatible with coverage.** Equivalently, under the same placement of 150 and 210 but without prescribing the witness sets, **quarter 3 belongs to at least one of $A,B$**. The equivalence follows from [the six-quarter bound](../sixQuarters/README.md#conditional-theorem).

## Proof

The [twenty comparisons in region 0](../power420/README.md) force 420 into region 1. By [the location of 280](../side280/README.md) we may put 280 in quarter 0 after a simultaneous interchange of 0 and 2. Thus [the comparison on the first half](../joint378/README.md) forces 420 onto $H_1$. We now test this last possibility.

Use [the same joint bound](../joint378/README.md#joint-bound), keeping the four choices $r$ for the quarter of 88. Add [the odd placements of 112, 240, 336 and 462](../powerOdd/README.md). The address of 420 in transformed coordinates is now 10 modulo 12. Move its mark to the other half. In particular

```math
n=\min(6-7b,1+z[q\bmod4\ne3]+[q\bmod4=0]+z[q\text{ odd}]).
```

In `101` with $r=3$ also use [the placement of 198](../powerThree/README.md). It fixes a third in region 1. Write $i=0$ if this is the third of 126 and $i=1$ otherwise, renaming the two other thirds if needed. In the remaining cases ignore the physical column of 198 by putting $i=3$. The mixed maximization retains just its region in all cases. Change the length at 11 to

```math
11c=1+z+[q\bmod4=r]+z[j\bmod3=i].
```

For the ninth $k$ of 378 use all three choices $0,1,2$ since when $i=1$ the third of 198 distinguishes the two alternatives outside the third of 126. Within any one third the three ninths are equivalent. All other lengths and the rule for combining bounds over $k$ are unchanged. In a file name the last two indices are $r,i$. The nine positive margins exclude every remaining possibility for 420, proving the claim.

## Verification

The [verifier](check.py) uses 907 regional tests. The smallest final floors in units of $10^{-15}$ are 367082792 in [fast](fast.txt) and 367082793 in [signed](signed.txt) arithmetic for `111-3-3`. The [rank audit](audit.txt) checks 283,248 projected residues. The [physical audit](physical.txt) covers 239 profiles. Use the [same inputs and price evaluators](../sixQuarters/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B physical.py | diff -u physical.txt -
~~~
