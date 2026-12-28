# Excluding the last case in 355T

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../../trim88/README.md#conditional-theorem) with 88 absent or even. Use the [transformed regions](../../routes389/README.md#proof). **The tuple `355T` is impossible.** The [first comparison](../README.md) reduces it to `1110Y-LSL`. Thus 112 is present on the large parity. Keep the small parity of 352 and the large parity of 448 throughout.

## Address of 112

Write $x=2q$ on the large parity. Use the [normalization of 28 and 40](../../digit210/README.md#the-physical-lengths). In the remaining orientation 28 has $q$ even and 40 has $q\equiv1\pmod4$. The halves of 60 and 100 have $q$ odd. Split according to the address $q_0\bmod8$ of 112, which is well defined since $112=16\cdot7$.

* In `F` the address is odd. The possible residues of $x$ modulo $\gcd(112,24)=8$ are 2 and 6.
* In `E` the address is even. We may take $q_0=0$ modulo 8, so the sole residue of $x$ used for pricing 112 is 0 modulo 8.

For the second assertion take a common period divisible by all moduli and by 16. In its binary coordinate only, replace $x$ by its bitwise exclusive-or with $2q_0$ when $4\mid x$, and fix all other addresses. Use the representative $0\le q_0<8$. This is an involution preserving each binary congruence partition. Indeed the low two bits are fixed. Within the class $0\bmod4$ the same bits are flipped at every address, preserving agreement to every higher depth. The odd prime coordinates are unchanged. By the Chinese remainder theorem every original congruence class goes to a single class at the same modulus.

The map fixes the small parity pointwise and preserves the regions. The only large-parity frame deletion is a full progression modulo 6. The half of 28 is preserved, and all addresses of 40, 60 and 100 are fixed. The large-region row choices, including 198 and 270, and the common digit of 70 and 210 at 5 are unchanged. The parity constraints on 352 and 448 are preserved. No other prescribed binary address is changed. Thus the normalization does not require independent choices in different tests.

## Additional compulsory length

In `E` the class at 112 contributes one individual length $1/7$ to the restrictions at 7 exactly where $q\equiv0\bmod8$, independently of the ternary coordinate. For the [high and pure comparison](../../full331/README.md#an-additional-discount-off-the-common-digit), replace the previous value of $b$ in both large regions by

```math
 b' = b + \frac{[q\equiv0\pmod8]}7.
```

Use $b'$ both outside the common digit of 70 and 210 and in the expression $b'+(1+z)/7$ at that digit in region $z$. This uses the sum of individual singleton lengths in the [physical comparison](../../digit210/README.md#the-physical-lengths), which permits repeated digits. The sum including the common-digit terms is at most $6/7$. The widths at 5 and 11 and the bound on mass away from the common digit are unchanged. Apply the correction before sorting the eight binary addresses and the ternary rows. In `F` simply keep the previous widths.

The mixed comparison and its excess correction are unchanged. In particular 112 remains a single mixed label. The [weighted price calculation](../../join210/check.py) sums the compatible charges of both regions over all tests before maximizing over the specified residues. No extra price for 112 is added.

## Verification

The [verifier](align.py) checks the permutation on binary residues modulo 16, checks the price of 112 in isolation and checks both integer certificates. It independently recomputes the high and pure bands in `E` from all eight binary addresses and all 81 rows per large region. The [replay](replay.txt) covers 221 tests including 64 double events, 54 sets of ordinary widths and 38 sets of adjusted widths. The margins below are normalized by test weight, multiplied by $10^{15}$ and rounded down.

| Case | Tests | Lower bound |
|---|---:|---:|
| `355T-1110Y-ESL` | 139 | 13,750,895,417 |
| `355T-1110Y-FSL` | 82 | 398,142,499,552 |

Both lower bounds are positive. Together with the preceding 31 certificates this excludes the entire tuple.

Use the [two external inputs](../../choice389/README.md#replay) and run from this directory. The [optional accelerators](../../digit210/README.md#exact-checks) are selected by adding `--fast --paired`.

~~~sh
python3 -Bu ../check355.py "$NOTE25" "$UPDATE"
python3 -Bu align.py "$NOTE25" "$UPDATE"
~~~
