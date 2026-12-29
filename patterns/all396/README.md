# Locating 396 in 1010Y across the seven T tuples

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In orientation `1010Y`, **396 belongs to the progression of 42 modulo 6 and has a private point**. This applies to [all nine tuples](../thirds0103/status.md#counting-the-remaining-assignments).

In particular 396 differs from 22 and 66 modulo 11. If 396 agrees with 198 modulo 9, then it differs from 198 modulo 11. In each case agreement would put the entire class of 396 inside a class with smaller modulus.

## Proof

The [comparisons at 330 and 396](../pair330/README.md#conditional-theorem) give the result in both D tuples. They also force 330 into region 1 in every T tuple. Keep that placement and suppose 396 is absent or outside region 1. Use [the same domains and ordinary comparisons](../pair330/README.md#regional-comparisons) with 112 in the half of 28. Check each of ELL, ELS, ESL and ESS at 112, 352 and 448. Charge 330 in region 1 only. Maximize the price for 396 over a single address modulo 12 outside region 1, using a nominal address for absence.

In `330T` and `335T` use the four files labeled `333T`, recomputing every price on the actual tuple. In each of the other five T tuples use the four files bearing its own name. Only for `333T-ELL` and `555T-ELL` apply the [split H1 and G270](../pure576/README.md#split-in-1010y). Use the same weights on both alternatives. These two tuples retain all 81 rows in each large region. Each comparison gives a positive margin. Removing a redundant class at 396 preserves the hypotheses and the placement of 330, proving the private-point assertion.

## Verification

The [verifier](verify.py) checks all 30 comparisons using 20 vectors. The [transcript](replay.txt) records 2,527 tests, 970 double events and 251 width checks. The minimum normalized margin rounded down at scale $10^{15}$ is 4,758,690,362.

Use [the external inputs](../choice389/README.md#replay) and run in this directory. The optional flags `--fast --paired` enable the integer accelerators.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
