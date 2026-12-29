# Twelve necessary locations when 88 has no private point in the progression of 42

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Continue under the [hypotheses and four residual tuples](../second88/README.md#conditional-theorem). Thus `0100000` holds and the private points of 88 miss $R_1$, the progression of 42. For each of `333D`, `333T`, `555D` and `555T` we obtain the following necessary conditions in the original coordinates.

| Location | Moduli |
|---|---|
| Odd parity | 112, 196, 352, 448 |
| $R_0$, the progression of 30 | 330, 396, 462 |
| $R_1$ | 126, 210, 336, 378 |
| Either $R_0$ or $R_1$ | 180 |

The table leaves eight assignments across the four geometries.

## Proof

Use [the `F0` comparison](../second88/README.md#proof) with 150 and 198 in region 0 and 100 and 250 on the large parity. As there, 88 is charged only in region 0. No other charge is dropped. Retain 256 on the large parity in D and use the column deletion in T. The extra restrictions below do not change the estimate of the singleton lengths. The argument for [keeping 88 in the mixed order](../col88/README.md#regional-deletion) applies also in the 113 tests of region 1 where 88 precedes another label.

For each geometry the number after the hyphen names the label whose location we are testing. The [rules](rules.py) give all the destination masks. Each comparison bounds every assignment satisfying the indicated assumptions and violating one row of the table.

1. Test 352 on the small parity. This also covers its absence.
2. With 352 on the large parity, test 396 outside region 0, and separately 462 outside region 0.
3. With 352 on the large parity and 396 and 462 in region 0, test each remaining modulus separately outside its stated set. In particular 180 is tested in the small regions. No locations proved at this step are used to justify other comparisons in this step.

The tests allow missing labels and labels missing the free grid a small nominal destination. Their charges there are nonnegative. Every label in the table therefore occurs. For a class such as 330 confined to region 0, removal if redundant would preserve the hypothesis on 88. This argument need not apply to a class meeting region 1.

The [integer calculation](replay.txt) enumerates allowed choices. The [rational calculation](confirm.txt) maximizes the combined charges. Across 48 files the minimum margins in units of $10^{-15}$ are 665411910 and 665411911. They are positive, as required for a contradiction in each comparison.

The exclusions can overlap. The [audit](audit.txt) checks all $4\cdot2^4\cdot4^8=4194304$ placements, using the same twelve masks on each of the four geometries. Exactly two choices per geometry escape them, as stated. It also checks the 108 comparisons using 3,269 regional tests and 4,504 shape records.

## Reproduction

Use [the external inputs](../choice389/README.md#replay). From this directory run

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE"
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py
~~~

Compare the price calculations to the two archived outputs before auditing them. The first two commands accept a final `--fast` for the [optional helpers](../col88/README.md#reproduction).
