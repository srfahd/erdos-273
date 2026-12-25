# The two residues modulo four in profile (11,2)

**Fahd AfwAllah** · 25 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

**Conditional result.** Adopt the [339 setup](../case339/README.md) with the [adaptive test for 22](../adaptive339/README.md) and its external hypotheses from the [Pérez archive](https://github.com/sergiopereez/erdos-273/releases/tag/notes-1-25-v1). We have not independently derived all of these estimates. In translated coordinates, for all 18 pairs at 36 and 72 of signature $(11,2)$, a cover would require

```math
a_{28}\equiv a_{60}\equiv 0\pmod 4.
```

No upper bound on the moduli is assumed. The proof does not need the additional restrictions at 66, 96 or 108.

## A class with three available columns

The classes at 28 and 60 are necessary and even. Consider either $m=28$ or $m=60$ with residue 2 modulo 4. In binary columns modulo 16 it can act only at addresses 2, 6, 10 and 14. Address 2 belongs to the initial class at 16. Thus it can act on at most three columns, with its usual restrictions at the other primes. This is a union of binary addresses with one common assignment at the other coordinates. It remains a single label.

In the initial-interval comparison, the activity indicator of this label is a single bit. The rearrangement of a binary address set works for any cardinality, by exactly the same increasing-differences argument as for a single residue. Indeed, hold the other coordinates fixed and move the activity sets toward nested sets by replacing two incomparable lists of active labels by their union and intersection. Supermodularity guarantees that the sum of the two charges cannot decrease. At each step the sum of the squares of the list sizes strictly increases. The terminal sets therefore give initial intervals after sorting. The free-domain indicator can be included by multiplying the nonnegative increasing charge by that indicator. Extra positions of an address set outside the domain are harmless. We can first enlarge the binary set to the three indicated columns, then apply this comparison and the usual ternary comparison.

After removing the five initial classes and those at 36 and 72, the nine even rows modulo 9 have widths 6 once and 7 eight times on the grid modulo 144. This holds for every pair in the signature. Thus in every even row the first four columns are fully available after compression. With column indices starting at zero, columns 0 and 1 belong to ranks at least 3. Columns 2 and 3 have binary rank 2. At every finer ternary rank, exactly one of these last two columns is active for the three-column address, whenever its ternary restriction is satisfied. All other rank conditions are identical across the two columns.

## Averaging the prices

For the first calculation, give the label binary depth 2, activating four columns. For the second, give it depth 3, activating two. Keep all other coordinates and the same order. For 28 always use a constant cap at 7, so that the marker for 28 cannot change the cap. The other markers are unchanged. In each even region, on every allowed sublist, the low charge after compression is the arithmetic mean of the corresponding charges at the two depths. Outside rank 2 the charges coincide. Inside it, the two equal strips give the two respective values. Hence the average of the two ordered marginal bounds is an upper bound. In the odd region the specified label is absent. Both bounds apply there and can also be averaged.

The [checker](check.py) averages with upward rounding. The pure terms, remainders and high prices are unchanged. It uses [the joint deduction](../even339/README.md#keeping-the-six-label-deduction-after-changing-the-domain) for the six other pure labels in the even regions after checking their individual maxima. As in the [40 calculation](../meet339/README.md) every test sum permits independent redistribution of the charges subject to the given inequalities. The adaptive tree checks that all choices are included, up to permutations of identical unused regions.

| Intersection with 16 | Parity of 88 | Leaves | Region tests | Least margin, floor at scale $10^{15}$ |
|---|---|---:|---:|---:|
| 28 | Even | 12 | 584 | 6241521135 |
| 28 | Odd | 12 | 607 | 6848766439 |
| 60 | Even | 2 | 145 | 23089523307 |
| 60 | Odd | 2 | 152 | 22423307324 |

All margins are positive. As usual 88 may be inserted if absent. This proves both asserted congruences.

## Replay

Set `NOTE25` as in the [375 calculation](../case375/README.md#replay) and run in this directory.

~~~sh
python3 -Bu check.py "$NOTE25" --fast
python3 -Bu audit.py "$NOTE25" --fast
~~~

Compare [replay.txt](replay.txt) and [audit.txt](audit.txt). The [audit](audit.py) prices the two strips separately before adding, with a different rounding error. It checks the same [multipliers](cert.json.gz). Both commands also work without `--fast`. The optional [search](search.py) takes the same arguments and dependencies as the [even-even search](../even339/README.md#replay).
