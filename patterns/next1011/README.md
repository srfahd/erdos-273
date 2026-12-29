# Can the earlier weights also exclude 1011 at E?

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Scope

Under [the twelve pairs, frame and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even, suppose 40 and 100 differ from 28 modulo 4 and 60 agrees with 28 modulo 4. The [exclusion of 1010Y](../common180T/conclusion.md) forces 270 into the progression of 42 modulo 6. This is `1011`. In this key 198 has no prescribed location. The [orientation comparisons](../allT/README.md) leave only E at 112, the half of 28.

## Signed test

Take every existing weight file for `1011` from [the seven T grids](../allT/) and [the two D grids](../bothD/). Each uses F or S at 112. First recompute its original positive margin. Then put 112 in E with octant zero and reevaluate the same multipliers, including the corresponding compatible charges, physical high and pure bands and the support bound on unlisted moduli. Keep the same choices at 352 and 448, including unrestricted ones.

The [23 comparisons](replay.txt) are all negative after transfer. The largest lower bound, multiplied by $10^{15}$ and rounded down, is $-203000265995$ in `555D-1011-F`. Thus none of these vectors proves an additional exclusion. The signs make no assertion about feasibility of `1011` or optimality of the weights.

In particular, when moving 270 to the progression of 42 one loses the deduction that 198 lies there and the compulsory ninth in the progression of 30. The overlap credits involving that ninth cannot be reused without a new argument. A specific next test is to separate the locations of 198 in `555D-1011-E` before optimizing new weights.

Run the [test](verify.py) in this directory with [the two external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the integer accelerators.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
