# Private cells of 1008 on the small parity

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates of the support theorem](../supportDKX/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. Suppose 270 has even residue and 180 lies in $R_0$.

Use [transformed coordinates](../gridDV/README.md#the-small-parity). If 1008 lies in region 3 or 5, **at least 326 of its 432 cells modulo $P=256\cdot243=62208$ contain a private point**. In particular its class is disjoint from each of 96, 108, 192, 432 and 576.

* If 1008 and 576 are both in region 3, they occupy the two families 7 and 15 modulo 16 in some order, and 432 is in region 5.
* In region 5 the class at 1008 occupies the third opposite 108. If 576 is also there, 1008 and 576 occupy the same third and distinct residues modulo 16.

## Exception rates

Take the seven placements and all tests as defined in the [support calculation](../supportDKX/README.md). In a fixed placement let $g$ be demand less charges, including the intersection credit on the demand side, with the original placement maximum for each label. Write $M$ for the charge of 1008, already in mass units. Both quantities include the test weights before normalization.

Remove 1008. It contributes no prescribed physical mark, clipping prefix or intersection credit. Thus $g+M$ is a valid lower bound on the resulting deficit, using the same orders. Indeed the [mixed upper bound](../rederive339/README.md#3-derivation-of-the-low-prices) on the sublist still uses the original prices on that sublist by increasing differences. The high terms and pure prices are unchanged. Apply this removal inside the calculation only, retaining the original address restrictions for all other labels.

The only newly uncovered points are private to 1008. We can pay for them by the [exception argument](../exposed352X/README.md#how-to-charge-an-exposed-residue). Suppose 1008 lies in the small region $z$. Its trace modulo $P$ consists of $P/\gcd(P,1008)=432$ cells. In each such cell it selects one residue at 7. A regional test of weight $w$ in $z$ with cap $e/1000$ at 7 charges at most

```math
\frac{w}{\operatorname{lcm}(P,1008)}\frac{1000}{1000-e}
=\frac{w}{7P}\frac{1000}{1000-e}
```

to this part of the cell. This uses the conditional marginal bound at 7, integrated over the subprobability at 5. The [weighted test in region 3](../fifth180V/weighted3.md) has pointwise weight at most one. Tests outside $z$ require no such payment. Let $r_z$ be the sum of these rates over all tests in $z$. Every comparison therefore requires at least $\lceil (g+M)/r_z\rceil$ private cells. The minimum over all seven comparisons and both regions is 326.

## Intersections

For $n$ dividing $P$, an intersection with the class at $n$ would forbid private points on $P/\operatorname{lcm}(144,n)$ cells, since $\gcd(P,1008)=144$. These losses for $n=96,108,192,432,576$ respectively are $216,144,108,144,108$. Each exceeds $432-326$.

A private cell on the small parity has transformed residue 3 modulo 4. In region 3 the family 11 modulo 16 has at most four columns left after [the twelve deletions at 96 and 192](../restoreX/README.md#disjointness-and-private-cells), giving at most $4\cdot27$ private cells of 1008 there. Its residue modulo 16 must therefore be 7 or 15, with residue 3 modulo 9 on the wide rows. The [same two families](../restoreX/README.md#the-eight-pure-labels) apply to 432 and 576 in region 3. These three classes are pairwise disjoint, and any two in that region agreeing modulo 16 would intersect, since their pairwise greatest common divisors are all 144. Thus if 1008 and 576 are there, 432 must be in region 5.

In region 5 the free cells occupy two thirds modulo 9. Agreement of 1008 with 108 modulo 9 would give agreement modulo 36, their greatest common divisor, and hence an intersection. Also 576 in region 5 cannot share the third of 108. Their intersection would cost 36 cells, exceeding the [loss budget below 24](../restoreX/README.md#the-eight-pure-labels). Thus 1008 and 576 in that region must occupy the same third, and disjointness forces distinct residues modulo 16.

## Verification

The [verifier](check.py) uses [four new lists](weights.gz) and three of the [support lists](../supportDKX/weights.gz), with 965 regional tests. Both [fast](fast.txt) and [signed](signed.txt) modes report the least private count and the normalized floor of $g+M-324\max(r_3,r_5)$ in units of $10^{-15}$. The threshold 324 tests the smallest forbidden intersection of 108 cells. The [audit](audit.py) sets every price of 1008 to zero and reconstructs the exception rates separately, [checking both counts](audit.txt) together with the positions and 18,000 physical cells. The [clipping check](review.py) recomputes [14,993 prices](review.txt) by direct integration.

After reproducing [the supporting table](../supportX60V/README.md#verification), use [the external inputs and evaluators](../grouped40V/README.md#verification) from this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
for script in audit review
do
    python3 -B "$script.py" "$NOTE25" "$UPDATE" --signed | diff -u "$script.txt" -
done
~~~
