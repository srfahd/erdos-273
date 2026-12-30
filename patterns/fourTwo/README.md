# Diagnostic for two and four witnessing quarters

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Scope

Use the hypotheses and notation of [the four-quarter result](../oneFull/README.md#conditional-theorem). One of $A,B$ is now known to contain every quarter. This diagnostic treats the size pairs $(2,4)$ and $(4,2)$. There are six choices of the smaller set. The simultaneous interchange of quarters 0 and 2 reduces these to `02`, `13`, `01` and `03`. We retain both orders and both orientations.

Keep [126 with 42](../force126T/README.md) and its column on the first third of that region. Use the other [basic physical lengths](../powerPair/README.md#proof) with the actual retained quarters, omitting all four parity tests and the restrictions conditional on two triples. In a whole-region test the complete support has binary depth one, the smaller support depth two. In a half test the intersection with a single retained quarter has depth three. In a test missing the entire support remove the corresponding label. No strip interpolation or extra intersection credit is used.

## Outcome

The [sixteen stored comparisons](fast.txt) all give negative rounded floors. The closest to zero occurs at `101-02-0123`, at −111374522330 in fast arithmetic and −111374522329 in [signed arithmetic](signed.txt), in units of $10^{-15}$. Even a negative exact value only shows failure of **these weights**. It does not show existence of a cover or rule out a better weighted inequality. In particular the [restrictions from adding absent classes](../sixReserves/README.md) are not used in this experiment.

## Reproduction

The [check](check.py) reevaluates 3,120 regional tests from the saved [weights](weights.gz). The [audit](audit.txt) covers 24 ordered positions, 503,552 projected residues and 672 physical profiles. Use the [same inputs and price evaluators](../sixQuarters/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
~~~

## Retaining the common digit in the full region

The closest case above has $A$ equal to `02` and $B$ equal to `0123`. Since $A$ misses a quarter, [70 and 210 must agree modulo 5](../allLeft/README.md). In this placement the pair occurs throughout the progression of 42. A [second diagnostic](group.py) uses the [grouped comparison](../together/README.md#a-group-with-a-changing-support) whenever $2\gamma_7/7\le 1$. The physical lengths and retained supports are the same as above. There is no mark for 330 and no mark for either 280 or 420. The weights were selected again for this comparison.

These two stored runs use 386 regional tests, 119 of them grouped. For `101` the floor rises to −88033738197 in both modes. For `111` it is −126071714133 in [fast](group-fast.txt) and −126071714132 in [signed](group-signed.txt) arithmetic. Thus the grouping and new weights together still leave a deficit in the argument. This is a diagnostic only. After [building both evaluators](../oneFull/README.md#running-the-22-tables-together) run

~~~sh
for mode in fast signed
do
    python3 -Bu group.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "group-$mode.txt" -
done
~~~
