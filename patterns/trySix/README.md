# An inconclusive comparison at three quarters per progression

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Scope

Use the hypotheses and grid tests of [the six-quarter theorem](../sixQuarters/README.md). Suppose both sets of witnessing quarters are contained in $0,1,2$. By the theorem both would have to be exactly this set. Consider this one pair of sets for each of `101` and `111`. Impose three further restrictions in the [transformed regions](../routes389/README.md#proof).

| Label | Placement | Projected address |
|---|---|---|
| 126 | Region 1 | 4 modulo 6 |
| 280 | Quarter 0 | 0 modulo 8 |
| 420 | Region 1, half 0 | 4 modulo 12 |

The first restriction follows from [the location of 126](../force126T/README.md). The last two select a particular subcase. No relation between the digits of 70 and 210 is imposed.

## Diagnostic

Use the same [physical lengths](../sixQuarters/README.md#physical-lengths) and mixed prices as before. In each region only the relevant shortened label uses length $3/8$ on the binary axis. Restrict the address of 126 in the mixed prices, leaving its finer position free and omitting it from the compulsory physical length. Apply the same convention to 280 and 420. The [verifier](check.py) also checks the compatible residues and recomputes the physical factors.

These are normalized floors for the stored weights in units of $10^{-15}$.

| Orientation | Tests | [Fast](fast.txt) | [Signed](signed.txt) |
|---|---:|---:|---:|
| `101` | 195 | −199687732126 | −199687732125 |
| `111` | 185 | −298804515138 | −298804515137 |

Neither weighted comparison gives a contradiction. These numbers establish neither the existence of the stated witnesses nor feasibility of the underlying system. Other weights, extra compulsory lengths and stronger comparisons could change the sign. In particular these are evaluations of integer weights, independent of the objective values during the floating point search.

Use the [same inputs and evaluators](../sixQuarters/README.md#verification) and run in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
