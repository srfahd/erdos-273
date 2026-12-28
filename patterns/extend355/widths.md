# Locating 256 and the ternary digits of 108 and 486

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Under the [hypotheses for 162 outside the region of 108](README.md#conditional-theorem) the **original residues** satisfy

```math
 a_{256}\equiv10\pmod{16},\qquad
 a_{108}\equiv a_{486}\pmod9,\qquad
 a_{108}\not\equiv a_{486}\pmod{27}.
```

The three classes at 96, 192 and 256 are pairwise disjoint.

## Proof

Use the [previous partition](README.md#proof-of-the-comparison). It suffices to handle `313T-1010Y-E`, `313T-1111-E` and `353T-1010Y-E` with 352 and 448 unrestricted. We give three separate comparisons. Use rows modulo 243 and binary columns modulo 256. In all three cases use the usual lists of widths outside the region under discussion.

By the [grid calculation](../routes389/audit.py), region 3 starts with 27 wide rows and 27 narrow rows. The wide rows all share one residue modulo 9. On a wide row the available binary columns have original residues 6, 10 or 14 modulo 16. On a narrow row only 10 is available. These assertions follow by enumerating the frame modulo 144. The maps between frames preserve agreement modulo 9 on the small parity and translate all binary coordinates by one. The binary normalization for 112 fixes the entire small parity. Removing the classes at 108 and 486 costs at most ten rows. We retain 44 rows, at least 17 of them wide.

* **K.** If 256 avoids 10 modulo 16, retain 47 columns on 17 wide rows and 16 on each of the other 27. The narrow rows lose nothing, and any extra wide rows have at least 47 available.
* **W.** If 108 or 486 misses the wide residue modulo 9, at most nine wide rows are lost. Retain 47 columns on 18 wide rows and 15 on the other 26. The deduction of one on each row allows any placement of 256.
* **M.** In region 5 there are 54 wide rows, or 51 after dropping three for 162 in `353T`. At 96 and 192 remove at most eight and four columns respectively in every row. If 256 meets either class then its column is already among these twelve. Indeed the ternary conditions of 96 and 192 hold throughout this region and their binary periods both divide 256. Retain 36 columns on every row.

For each of the three hypotheses the [exact calculation](refine.py) uses the enlarged sets for demand, mixed charges, pure charges and later bounds together. In particular, if the retained widths in decreasing order are $w_i$, the numerator used in the ordinary pure price for $m$ before rounding is

```math
\sum_{i\le 243/\gcd(m,243)}
  \min(w_i,256/\gcd(m,256)),
```

with absent widths set to zero and denominator $\operatorname{lcm}(m,256\cdot243)$. This counts the possible rows and columns compatible with a single residue. The [high and pure width audit](../full331/audit.py) in the two large regions is unchanged.

| Comparison | Tests | Minimum normalized margin times $10^{15}$ rounded down |
|---|---:|---:|
| [K](K/replay.txt) | 398 | 13,032,444,934 |
| [W](W/replay.txt) | 392 | 37,418,767,643 |
| [M](M/replay.txt) | 372 | 116,581,997,162 |

All three hypotheses are therefore impossible. Both 108 and 486 use the wide residue modulo 9. Their disagreement modulo 27 was [proved earlier](README.md#conditional-theorem). The exclusion of M gives the two disjointness assertions involving 256, and 96 and 192 are already disjoint by [necessity of 192](../opposite/locations.md#comparisons-with-two-small-ternary-destinations).

Use the [same inputs and flags](README.md#reproduction).

~~~sh
for mode in K W M
do
  python3 -Bu refine.py "$NOTE25" "$UPDATE" "$mode"
done
~~~
