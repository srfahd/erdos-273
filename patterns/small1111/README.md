# The parity of 198 in orientation 1111

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. Use original residues. Suppose 40, 60 and 100 differ from 28 modulo 4 and 270 lies in the progression of 42 modulo 6. Then **198 must occur with an odd residue and a private point.**

## Proof

These assumptions give `1111`. The two D tuples are [already excluded](../bothD/README.md#conditional-theorem). In each of the [seven T tuples](../allT/README.md#conditional-theorem) we know that 112 is in the half of 28, so we may use the E comparison. Use the same domains and the same restriction on 198 as in [the parity calculation for 1011](../small1011/README.md#proof). The only change of orientation places 60 in the half opposite 28. In particular use this new address both for the aggregated charges and for the physical lengths, keeping the ninth of 270 in region 1.

The maximum over addresses 3 and 5 modulo 6 in the transformed grid allows every small-parity 198. No locations of 180, 330 or 336 are imposed. The strict bounds exclude each of the seven cases. An absent class could receive the same charge nominally, and deleting a redundant 198 preserves all the hypotheses.

## Verification

The [verifier](verify.py) invokes the [same pricing code](../small1011/verify.py) with the key `1111`. Its [seven positive comparisons](replay.txt) use 580 tests including 181 double events and check 179 sets of widths. The minimum normalized lower bound, multiplied by $10^{15}$ and rounded down, is **19,374,084,264** in `330T`. Each line lists the tuple, test count, double-event count and margin.

Use [the two external inputs](../choice389/README.md#replay) and run from this directory. The optional flags `--fast --paired` enable the integer accelerators.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
