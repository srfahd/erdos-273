# Four odd classes when both sets of witnesses are 012

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../finish1100/README.md#conditional-theorem), word `0100100`, [geometry `555T`](../loss0100/README.md#geometry) and orientation `101` or `111`. Suppose 150 lies in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42 modulo 6. Assume that **the sets $A,B$ of [witnessing quarters](../sixQuarters/README.md#conditional-theorem) are both `012`**. Equivalently, neither set contains quarter 3. This equivalence follows from the six-quarter bound.

**The classes at 250, 270, 280 and 420 all occur and are odd.** The classes at 270 and 420 each lie in $R_0$ or $R_1$. No relation between the digits of 70 and 210 is required. In particular both 280 and 420 can be retained as actual positions in [the grid modulo 25 and 7](../liftR1/README.md#two-tests-on-the-same-grid).

## Proof

Use [the placement of 126](../force126T/README.md) in $R_1$, normalizing its third to zero among the ternary thirds of this progression. For each of the four moduli in turn suppose that its class is absent or even, assigning a nominal even address if absent. This means odd parity in the [transformed regions](../routes389/README.md#proof). Impose residue 0 modulo 6 on 150 and residue 4 on 210 and 126 in those coordinates. Keep the other three classes unrestricted in each comparison.

Use [the two local replacements](../sixQuarters/README.md#five-retained-quarters) in quarter 3 of the respective progressions. Retain the original assignments on quarters 0, 1 and 2. Thus in region 0 the mixed activity of 150 has binary length $3/8$ on the full axis, and likewise for 210 in region 1. Apply the [same strip average](../sixQuarters/README.md#three-quarters-in-a-mixed-test) in depth-one tests in **both** regions, since each region has exactly one such shortened label. The term constant in the rank at 5 is unaffected by shortening either label as both are divisible by 5. All other tests have the dyadic intersections of those three quarters with the tested address.

Use the [same physical bounds](../sixQuarters/README.md#physical-lengths) with one change. Add the column of 126 on the indicated third of region 1. This condition counts with multiplicity even on fibres where the column can be moved by a local replacement. For binary eighth $q$, ternary ninth $j$ and region $z$ this gives
```math
7b=[q\text{ even}]+z(1+[3\mid j]).
```
There are at most three such columns before the two ordinary marks. Use the same ordinary mixed prices, recomputing the high and pure bounds and [compressing the two axes](../octQ0/README.md#tests-at-depth-four) with this column included. No extra mixed or overlap credit enters.

All eight comparisons give positive margins, contradicting the nonpositive bound required of a cover. If the class at 270 or 420 lay in the progression already covered by 6, deleting it would preserve both tests in $R_0$ and $R_1$, so this is excluded too. A deletion inside either progression might change the sets $A,B$. The proof does not infer a general private point claim from necessity alone.

## Consequences

Every odd 280 in quarters 0, 1 or 2 has a private point in $R_1$. Every 420 in $R_1$ has a private point there since its half meets at least one of these quarters. If both are active in one of these quarters in $R_1$, on a single witnessing fibre all four positions at 70, 210, 280 and 420 have private points. Hence these four cells are distinct. These assertions follow from [the second test](../liftR1/README.md#private-lifts-in-the-progression-of-42), using only the actual support of the odd labels.

## Verification

The [verifier](check.py) uses 1,238 regional tests in eight comparisons, including 74 strip averages. The [audit](audit.txt) checks 251,776 projected addresses, the intersections with the masks, and the physical coefficients of 321 profiles. The smallest normalized floors are 19295442886 in [fast](fast.txt) and 19295442887 in [signed](signed.txt) arithmetic, in units of $10^{-15}$ at `111-012-012-250`.

Only the integer weights from the linear programming search enter verification. Use the [inputs and price evaluators](../sixQuarters/README.md#verification) and run in this directory.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
