# A fixed pair of octants on four T tuples

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Scope of the test

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even. Use orientation `1010Y` on `333T`, `335T`, `553T` or `555T`. Impose **all** the following additional conditions.

* The parity string is ESL or ESS. In particular 352 is on the small parity and 448 on the indicated parity.
* At 180 use `011-G`. Thus 180 is in region 0 in the odd half of $q$, its third misses the ninth of 270 and both use the digit of 70 modulo 5.
* The class of 750 is in region 0.
* In the coordinates $x=2q$ with 112 at octant zero, 336 is at $q=2\bmod 8$ and 400 is on the large parity at $q=1\bmod8$.

These are restrictions for an experiment on T. The [D argument](../pure576/oct400.md) does not establish them on T.

## Method and results

Use the [same physical sums and charges](../pure576/oct400.md#one-octant-across-both-large-regions). In these four tuples 486 lies in a small region, leaving both large grids with 81 rows of 128 columns. The [locations of 330, 336, 378 and 396](../all336/README.md) apply on T. In the small regions use the T domains with a column already removed at 256. Apply [method G](../pure576/first.md#credits-and-prices) with no overlap credit. The [verifier](verify.py) uses a separate stored vector for each of the eight cases, with the [signed evaluation](../pure576/remaining.py) on the original T grids.

| Tuple | ESL | ESS |
|---|---:|---:|
| `333T` | −64,654,510,382 | −66,899,099,443 |
| `335T` | 2,982,360,579 | −4,927,863,879 |
| `553T` | 24,211,753,407 | 32,699,714,642 |
| `555T` | −45,498,663,909 | −36,417,701,890 |

These are normalized lower bounds multiplied by $10^{15}$ and rounded down. The three positive entries exclude only their specified intersections of conditions. The five negative entries leave these comparisons inconclusive. The [transcript](replay.txt) contains 663 tests including 233 double events. None of the eight cases removes a full orientation from the [combined count](../thirds0103/status.md#counting-the-remaining-assignments).

## Reproduction

Use [the external inputs](../choice389/README.md#replay) and run from this directory. The optional flags `--fast --paired` enable the integer accelerators.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
