# Locating 270 in orientation 101 for 0100100

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0100100`, [geometry `555T` or `553T`](../loss0100/README.md#geometry) and [orientation `101`](../traceOneFull/README.md#proof). Write $R_0,R_1$ for the original progressions modulo 6 of 30 and 42 respectively. Suppose 70 has no private point in $R_0$. **Then 270 occurs in $R_0$.** No condition on 250 is needed.

## Proof

Use [agreement at 5 in `555T`](../other0100/README.md) or [in `553T`](../other553T/README.md). Thus 210 is in $R_1$ and shares the digit of 70 at 5, with a different digit at 7. Use also [the location of 270 in `555T`](../demand270/README.md) or [in `553T`](../demand553/README.md). It suffices to exclude 270 in $R_1$.

Use [the transformed regions](../routes389/README.md#proof) with binary eighth $q$, ternary ninth $j$ and large region $z$. Normalize 126 to third zero of region 1. In cases L0 and L1 put 270 on ninth $n=0$ and $n=1$ respectively in that region. Use the [seven cases of 112 and 88](../close270/README.md#proof) in each relative third. The same binary permutations apply here since they preserve each half and quarter 1. In particular 28 uses the even half and 40 uses quarter 1. The class at 100 uses the odd half. The class at 60 now uses the even half in region 0.

Write $I$ for the indicator of the prescribed eighth of 112 and $K$ for the indicator of the prescribed quarter of 88. Use zero for an unspecified position. Before the marked targets take the following lower bounds on individual lengths.

```math
\begin{aligned}
1000a &= 200+240[z=0]+40[q\text{ odd}]+200[q\bmod4=1]\\[1pt]
      &\quad +200[z=0][q\text{ even}]+200[z=1][j=n],\\[1pt]
7b &=[q\text{ even}]+z(1+[3\mid j])+I,\\[1pt]
11c &=1+z+K .
\end{aligned}
```

Keep the mixed charge of 250 unrestricted and omit its contribution to $a$. Keep only the region restriction for 270 in the mixed comparison. Use [the same grouped prices and eighth tests](../close270/README.md#proof), omitting 70 locally in region 0 and using the enlarged common digit in region 1. Take no intersection or overlap credit. Use the actual [small-region diagrams](../other553T/README.md#proof) and charges for each geometry.

## Exact checks

The [verifier](check.py) uses seven files of multipliers, each tested for both relative thirds and in both geometries. The [audit](audit.txt) covers 576 nominal placements per geometry, 881,216 projections and 94,752 physical cells with multiplicity. There are 3,772 tests with multiplicity, including 828 omissions of 70 and 860 grouped prices. The [fast](fast.txt) and [signed](signed.txt) comparisons give the same minimum normalized floors in units of $10^{-15}$. These are 10893340492 for `555T` and 5224327457 for `553T`, both in L0Q3. Thus all 28 comparisons are positive, contradicting the nonpositive comparison required for a cover with 270 in $R_1$.

Use the [external inputs](../choice389/README.md#replay), [ordinary price evaluators](../more198Z/README.md#replay) and [optional grouped evaluator](../pairedFast/README.md). In this directory run with assertions enabled. Omit `--paired` to use the Python grouped calculation.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" --paired | diff -u "$mode.txt" -
done
~~~

## Combined coverage

Run `python3 -B coverage.py` to cross-check the 90 comparisons in this note, [prefix270](../prefix270/README.md) and the two notes on odd 250. It enumerates 442,368 nominal assignments across the two geometries, including both parities of 250 and all normalized positions of 270. Absence of 112 or 250 can be charged as a small-parity choice. This checks the case split and the signs recorded in both tables. Replaying the individual verifiers is necessary to certify the signs themselves.
