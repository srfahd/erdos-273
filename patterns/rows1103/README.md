# Locating 198 and 270 in 0101103

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional statement

Continue the [regional reduction](../regions1103/README.md) under the [same hypotheses](../trim88/README.md#conditional-theorem). In `0101103`, **198 must occur in the progression of 42, 270 in the progression of 30, and the residues at 40 and 60 must agree modulo 4.** Both 198 and 270 have private points. In particular the residue at 198 must differ from the residue at 66 modulo 66 and from the residue at 22 modulo 22. Similarly the residues at 270 and 30 must differ modulo 30.

Each of the 862 remaining tuples has 32 extensions from the four regions of 198, the four regions of 270 and the two relative halves of 40 and 60. Use the [file notation and joint prices](../row270/README.md#conditional-statement) at 198 and 270, fixing 126 in region 1. The regions paid by 66 and 88 are as in [the first stage](../regions1103/README.md#regional-comparisons). The extra length from 270 is used only when its class is present in the specified large region. As before an absent class can be assigned a small destination.

The [enumeration](audit.txt) leaves only `100` in `330`, `333D`, `333T`, `335T`, `550`, `553T`, `555D` and `555T`. All other geometries are excluded. Thus both 198 and 270 are necessary. If either class had no private point it could be removed without changing the word or frame.

## Losing up to three ternary rows

Use the [one-row-in-nine argument](../row270/README.md#one-ternary-row-in-nine) on a large region with 81 rows. If $k$ rows are removed then at least $9-k$ rows remain in the ninth selected by 270. We need $k=1$ for a removal by 486 and $k=3$ for a removal by 162. For a lower bound on the discount we may retain just $9-k$ of the additional restrictions. At a fixed orientation let $U,V$ be the sorted ordinary and augmented vectors, and let $L,H$ be the original inner and outer discount bounds. The 27 inner rows keep their ordinary values. The total is

```math
72U+(9-k)V = 8kU+\frac{9-k}{9}(72U+9V).
```

Applying the binary prefix bounds separately to the two terms gives $(27+5k)L+(54-6k)H$ for the total. Thus the inner bound is still $L$ and the $54-k$ outer rows use

```math
H'=\frac{5kL+(54-6k)H}{54-k}.
```

This includes the [one-row adjustment](../all270/README.md#losing-a-row-to-486). For a pure cylinder with $9\nmid m$, take the weighted mean of the ordinary and original whole-grid bounds with weights $8k/(81-k)$ and $(81-9k)/(81-k)$. Other pure and unlisted charges use their original minimum discounts. The [prefix audit](audit.py) tests all 801 possible caps and all orientations at 78, 80 and 81 rows.

## Verification

The 143 certificates contain 9,299 tests. The [first replay](replay.txt) and [second replay](confirm.txt) give minimum normalized margins of 1459540052 and 1459540053 in units of $10^{-15}$ in `1S-100`. The audit accounts for 27,584 extensions and 70 deferred assignments. The `--signed` helper clears the discount denominator after multiplying by the rank multiplicity. For ternary rank 1 this includes the factor $54-k$. The same [checked integer bounds](../loss0100/FAST.md#size-bounds) apply.

Use the [two external directories](../choice389/README.md#replay). The first command uses the optional [Note 25 helper](../case375/README.md#replay), the second uses the optional [mixed helper](../loss0100/FAST.md). Omit the final flag to use the rational kernel.

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2 --fast
python3 -Bu check.py "$NOTE25" "$UPDATE" 2 --signed
python3 -B audit.py
~~~
