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
