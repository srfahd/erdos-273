# A private point at 378 in all nine tuples

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. Use orientation `1010Y`. Write $R_1$ for the progression of 42 modulo 6. A private point belongs to just one class of the cover.

In [all nine tuples](../thirds0103/status.md#counting-the-remaining-assignments), **378 belongs to $R_1$ and has a private point**. In `555D`, **336 also belongs to $R_1$ and has a private point**.

In particular 378 differs from 42 modulo 7. If it agrees with 126 modulo 9, then it differs from 126 modulo 7. Indeed, 42 and 126 both divide 378, so containment would contradict the private point. In `555D`, 112 has a private point in $R_1$ and differs from 42 modulo 7, by the [exchange used in 333D](../pair330/README.md#regional-comparisons). To apply it without assuming a half for 336, observe that moving 112 over the old 336 preserves `1010Y`. If this move put 112 outside the half of 28 it would already contradict [the location of 112](../allT/README.md#conditional-theorem). Otherwise the new 336 in region 0 contradicts its location here.

## Proof

Use the [ordinary domains and orientation cases](../allT/README.md#reduction-and-comparisons). Only E is needed at 112. Use the same [vectors](../pure576/w/) as in the comparison for 432 and 576. Keep the full charge for both of those moduli and use the [support bound for unlisted labels](../tail355/README.md). For `330T` and `335T` take the vectors labeled `333T`, and for `553T` those labeled `555T`. In each case recompute all prices with the widths of the actual tuple.

Consider the two target labels separately. Suppose the target is absent or outside $R_1$. As in [the regional comparisons](../pair330/README.md#regional-comparisons), use the ordinary order in each test but omit the final price of the target in region 1. This is valid since each target is divisible by 6 and cannot meet any test there under this hypothesis. Keep the ordinary prices everywhere else.

Only for 378 in `333T` and `553T`, when 352 is absent or assigned to the small parity, apply the [split H1 and G270](../pure576/README.md#split-in-1010y). Each of these alternatives changes only the comparison in region 0. Assign an absent 352 to a nominal small address. Each split uses a single vector for both alternatives and leaves 448 unrestricted. Each weighted comparison has positive margin. Removing a redundant target preserves the orientation and tuple, proving the private-point assertions.

## Verification

The [verifier](verify.py) checks that the vectors partition the four strings at 112, 352 and 448 before the additional split, and that both comparisons of a split are positive. The [transcript](replay.txt) uses 14 existing files for 26 comparisons, with 3,107 regional tests, 1,186 double events and 250 width checks. The minimum normalized margins rounded down at scale $10^{15}$ are 1,101,830,869 for 378 and 413,307,717 for 336.

Use [the external inputs](../choice389/README.md#replay) and run in this directory. The optional flags `--fast --paired` enable the integer accelerators.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
