# Four unsuccessful comparisons in the half of 28

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Experiment

Start from [trial E](../join420R1/README.md#verification) for `0101100`, `555T`. The class at 420 lies with 42 modulo 6 and with 28 modulo 4, and its digit at 5 differs from the common digit of 70 and 210. Use the same mixed comparison in the half of 28. Leave the digit of 100 unrestricted.

Separate the addresses of 198 outside region 1 (N) or in it (Y). Also distinguish 270 in region 0 (0) or outside it (X). Both outside options allow absence. As in the previous tests, use 198 only in the address comparison. When 270 is in region 0, put it on ninth zero there and include its physical length of $1/5$ at 5 throughout that ninth. Then in that ninth the length in thousandths is

$$
L=648+40[q\text{ odd}]+200[q\bmod4=1].
$$

Keep the capped discount at 5, the joint correction on the digit of 70 and the ordinary mixed comparison in region 0. No correction for excess length above 800 is taken. In the X cases no physical length from 270 is used.

## Results

The [replay](check.py) gives the following normalized floors in units of $10^{-15}$.

| Case | Regional tests | [Fast](fast.txt) | [Signed](signed.txt) |
|---|---:|---:|---:|
| Y0 | 175 | −224201578659 | −224201578656 |
| YX | 170 | −185044919435 | −185044919432 |
| N0 | 172 | −113729250272 | −113729250269 |
| NX | 187 | −88481440464 | −88481440461 |

These multipliers give no contradiction in any of the four cases. This does not certify feasibility of a relaxation or existence of a covering system. The case NX is closest to zero for these particular files. A next test is to separate the half and third of 396 together with the eighth of 112 and the quarter of 88, using the [intersection term](../pair555T/product.md) where applicable. When combining it with a compulsory union, one must justify the savings for the shortened list before subtracting them.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay), then run here with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
