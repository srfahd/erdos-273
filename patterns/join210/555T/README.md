# A private point of 70 in each large region in 555T

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and external estimates](../../trim88/README.md#conditional-theorem). Suppose 88 is absent or has an even residue and the geometry is `555T`. Let $R_0,R_1$ be the progressions of 30 and 42 modulo 6 respectively. **The class at 70 has a private point in each of $R_0,R_1$.** Its residue differs from the residue of 30 modulo 5.

Use [the placement and domain for `555T`](../../digit210/555T/README.md). In particular 70 and 210 agree modulo 5 and differ modulo 7. Both have [private points in region 1](../../close210/README.md). If 70 lacked a private point in region 0, omit its price there and use the [double event in region 1](../README.md#suppressing-two-targets-with-a-common-digit). The [high and pure bounds](../README.md#high-and-pure-bounds) on both large regions are unchanged. Only the small regions change from `333T`. The price calculations use their new widths and the same refinement for partial rows. Split both `1010` and `1110` by placement of 198 as in [the previous comparison](../README.md#omission-in-one-region). The [verifier](../check.py) accounts for 256 assignments, with 180 and 240 unrestricted.

The [replay](replay.txt) covers 1,171 tests in 14 certificates. There are 549 different mixed requests of which 259 use the double event. The [audit](audit.txt) checks 665 sets of coefficients. The minimum normalized margin is 27018484326 in units of $10^{-15}$ in `555T-1110Y`. Hence 70 must have a private point in region 0 as well.

The [consequences for the gaps](../README.md#consequences-for-the-gaps) and the [two corollaries](../README.md#two-consequences-of-the-half-argument) apply verbatim with `555T` in place of `333T`. The insertions and exchanges there concern only 210, 420 and 630. None affects the defining destinations of 108, 162, 486, 96, 192 or 256.

## Reproduction

Use the [two external paths](../../choice389/README.md#replay) and run from this directory. The [optional accelerator](../../loss0100/FAST.md) can be selected by appending `--fast` to the first command. Double events use Python integers by default. Append `--paired` to use the [second accelerator](../README.md#optional-paired-accelerator).

~~~sh
python3 -Bu ../check.py "$NOTE25" "$UPDATE" 2 --555T
python3 -B ../audit.py --555T
python3 -Bu ../cross.py 3 --555T
~~~
