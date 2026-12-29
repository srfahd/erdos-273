# Locating 180 in 331D, 553D and 335D

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even. Use the [orientation codes](../extend355/README.md#proof-of-the-comparison). **In `331D` and `553D` with orientation `1010Y`, 112 cannot occupy the half of 28 on the large parity.** All positions of 240 and 420 and all choices of parities at 352 and 448 are covered. **In `335D` the same conclusion holds if at least one of 352 and 448 has large parity.** The `335D` comparisons here leave `ESS` to a separate argument.

## Physical comparisons

Apply [the same disjointness and location conditions](../extend355/pairs.md) as in the [nine-position argument for `551D`](../third180/README.md). In all three tuples 256 remains on the large parity. The following are the retained row counts and widths after discarding the widest rows and applying the column deletions. The notation $a\times b$ means $a$ rows of width $b$.

| Tuple | Region 0 | Region 1 | Region 3 | Region 5 |
|---|---|---|---|---|
| `331D` | $81\times128$ | $80\times128$ | $15\times48$ and $27\times16$ | $54\times36$ |
| `553D` | $81\times128$ | $81\times128$ | $26\times36$ and $27\times4$ | $42\times48$ |
| `335D` | $81\times128$ | $81\times128$ | $15\times48$ and $27\times16$ | $53\times36$ |

Indeed 108 and 162 occupy the same region and together cost twelve rows. The pair 96 and 192 costs twelve columns in the other small region. The label 486 removes one row from region 1 in `331D` and from region 3 in `553D`. In `335D` it removes one row from region 5. No alignment of these deletions with any ternary mark is needed.

For each of the stated parities, use the [nine positions of 180](../third180/README.md#the-nine-positions). The first letter `E` permits the normalization of 112 at $q=0\bmod8$. Use the direct physical comparison for codes `000`, `010`, `100` and `101`. For `001`, `011`, `110`, `111` and `300` use [the three alternatives at 5](../third180/README.md#three-alternatives-at-5). In all five of these cases 180 is absent from the ninth of 270. The complete set of 81 rows in region 0 therefore permits the same three calculations `H0`, `G150` and `G270`. The physical amount used for 180 in region 1 is computed relative to 126, regardless of the third of 198.

Apply [the depth-sensitive bound for the unlisted moduli](../tail355/README.md#support-before-the-low-primes) on the retained widths of each test. Within each group of depths and low-prime supports, sum the charges of all tests compatible with one address and take the maximum. This gives a common upper bound for every modulus in the group, regardless of its individual address. All other low, pure and high prices follow the same rules as in `551D`. The weights and orders can differ between tuples or cases.

## Verification

The [verifier](verify.py) reconstructs the partition and checks that every retained position uses either one direct comparison or all three alternatives. A filename denotes a vector of integer weights and lists of labels. It does not impose the geometry of the test. In `335D` the direct codes use their own weights, except that `101` reuses `100`. In the first two tuples direct codes `000` and `010` reuse weights from `G150001` and `G150011` without imposing the digit of 150. The one exception is `331D-ESL-010`, with its own `BASE010` file. The attempted transfer of `G150011` to this position had normalized margin $-95693948$ in the units below.

To reproduce the comparisons from this directory, use [the two external inputs](../choice389/README.md#replay). The programs also accept `--fast --paired` for the [optional integer accelerators](../digit210/README.md#exact-checks).

~~~sh
for grid in 331D 553D 335D
do
  python3 -Bu verify.py "$NOTE25" "$UPDATE" "$grid"
done
python3 -Bu contrast.py "$NOTE25" "$UPDATE"
~~~

Each [signed margin](contrast.txt) and each minimum below is the normalized value multiplied by $10^{15}$ and rounded down. The comparison with `BASE010` gives 27,897,079,836 in place of the failed transfer. Every required margin is positive. The first two minima occur in `ESS-010`. The third occurs in `ESL-011` in the `G270` comparison.

| Tuple | Files | Comparisons | Tests counting each use | Double events | Minimum |
|---|---:|---:|---:|---:|---:|
| [331D](331D/replay.txt) | 53 | 76 | 7,597 | 2,853 | 845,521,435 |
| [553D](553D/replay.txt) | 52 | 76 | 7,424 | 2,812 | 1,140,653,455 |
| [335D](335D/replay.txt) | 45 | 57 | 5,282 | 2,079 | 1,508,101,676 |
