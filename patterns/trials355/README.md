# Signed comparisons for the surviving tuples

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Scope

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even. Use [the two pairs](../extend355/pairs.md) and the [orientation codes](../extend355/README.md#proof-of-the-comparison). Throughout this experiment use `1010Y-ESS`. The label 112 is in the half of 28 and 352 and 448 are on the small parity. The label 270 is in the region of 30 and 198 is in the region of 42.

For each $x$ equal to 3 or 5 use the assignment $(x,x,z,8-x,8-x,t)$, with $z$ equal to 0, 1, 3 or 5. The suffix `D` means $t=0$ and `T` means $t=3$. The [ordinary weights](probe.txt) fail on all sixteen tuples. Two of these failures, `330D` and `550D`, have since been [overcome](../fine70/short.md).

In the remaining fourteen tuples, impose the additional condition that 270 uses the common digit $G$ of 70 and 210 modulo 5. The [second experiment](G270/) uses a separately chosen weight vector on each tuple and shortens the support of 70 in region 0. For `330T` and `550T` the shortened comparison has [80 retained rows](../fine70/short.md#the-even-half-of-60). All other tuples use [81 rows](../fine70/README.md#when-270-has-digit-g). Every resulting margin is still negative. The closest two to zero, in units of $10^{-15}$ rounded down, are `551D` at $-12951379999$ and `550T` at $-16643281624$.

These signed calculations test specific weights. A negative margin gives no obstruction to other weights, different tests or other methods. It does not construct a covering system. The files in this directory are excluded from the count of positive certificates.

## Additional information from 180 and 240

In the two closest cases keep the hypothesis on the digit of 270. Take the four possibilities given by two bits, first for 180 and then for 240. A one puts the class in region 1, the region of 42. A zero permits every other region. In the [weighted maximum](../join210/check.py) take a single address modulo 12 for 180, and modulo 24 for 240. Keep precisely the addresses having the required bit and leave all other prices unchanged. Both labels are [necessary](../thirds0103/status.md#restrictions-throughout-f1).

The [calculation](../fine70/cross.py) pairs the [four positive certificates](../fine70/cross/) with [four negative comparisons](cross/). Each entry in the [replay](../fine70/cross/replay.txt) is the normalized margin times $10^{15}$ rounded down.

* In `550T` the margins for `10` and `11` are 3,838,741,173 and 60,347,345,233. Thus 180 must lie outside region 1.
* In `551D` the margins for `01` and `11` are 472,679,591 and 62,563,835,804. Thus 240 must lie outside region 1.

These two conclusions require **both** `1010Y-ESS` and the specified digit of 270. They leave the count of six-coordinate tuples unchanged.

## Reproduction

Use the [two external paths](../choice389/README.md#replay). Both commands accept `--fast --paired` for the integer accelerators. Add `--cross` to the accelerated second command to compare the altered prices against the Python implementation. A final `PASS` verifies the stated signs, including the negative ones.

~~~sh
python3 -Bu probe.py "$NOTE25" "$UPDATE"
python3 -Bu ../fine70/cross.py "$NOTE25" "$UPDATE"
~~~
