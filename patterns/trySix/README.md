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

## Retaining the positions of 126, 280 and 420

The [second calculation](marks.py) keeps exactly the same weights. Include the column of 126 in the third $j\equiv0\bmod3$ of region 1, using the ternary ninth $j$. Mark 280 on quarter 0 in both regions and 420 on half 0 in region 1. In this example both labels are active in region 1 in quarter 0. Write $q$ for the binary eighth. With the notation of [the physical calculation](../sixQuarters/README.md#physical-lengths), keep $a,c$ and take

```math
\begin{aligned}
7b&=[q\text{ even}]+z(1+[3\mid j]),\\[1pt]
n&=\min\big(6-7b,\ 1+z[q\bmod4\ne3]+[q\bmod4=0]+z[q\text{ even}]\big),\\[1pt]
J&=\big(H_7(b+1/7)-H_7(b)\big)\sum_{i=1}^{n} w_i(a).
\end{aligned}
```

Here the initial 1 counts 70, followed by 210, 280 and 420 when active. At the maximum of four active targets with three ordinary columns, mark just the first three. Charge all of them in the ordinary mixed calculation. The truncation keeps the bound within the convex portion of the discount at 7. As in [the ordinary suppression argument](../six/events.md#suppression-order-and-events), successive targets of the same type use successive widths. All compulsory columns count with multiplicity. Apply the high and pure bounds with these values before averaging the sorted ternary strips.

| Orientation | [Fast](marks-fast.txt) | [Signed](marks-signed.txt) |
|---|---:|---:|
| `101` | −99219730866 | −99219730866 |
| `111` | −124033774179 | −124033774178 |

Both numbers improve but remain negative. This is a diagnostic on the same pair of masks, outside the proof of the six-quarter result.

The [independent audit](audit.txt) reconstructs the projected positions by divisibility and expands the bounds using complementary masses.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu marks.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "marks-$mode.txt" -
done
~~~
