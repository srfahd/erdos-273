# Excluding the odd half of 180 in 333D-1111-ESL

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even. In `333D-1111-ESL`, **180 lies in region 0 in the half of 28**. Together with [the digit of 60](../g333/README.md#conditional-theorem), this gives the same location of 180 for all three cases `ELL`, `ESL` and `ESS`.

## Positions

The [previous comparison](../g333/README.md) leaves only `000`, `110` and `111` in the [partition for 180](../double1111/README.md#partition). We exclude the latter two positions. Write $x=2q$ on the large parity. Thus 180 is assumed to be in region 1 with $q$ odd. In `110` its ternary third contains the ninth of 270. In `111` the two sets are disjoint. Both large regions retain all 81 rows.

For each of these positions split three further addresses.

| Case | 198 | 330 | 336 |
|---|---|---|---|
| `N` | outside region 1 | unrestricted | unrestricted |
| `YN` | region 1 | outside region 1 | unrestricted |
| `outside` | region 1 | region 1 | outside the even half of region 1 |
| `even` | region 1 | region 1 | region 1 with $q=r\bmod8$, for each $r=0,2,4,6$ |

A missing class can be assigned a nominal address outside region 1. In the mixed price comparison, maximize each label's total charge over its permitted addresses modulo the greatest common divisor of its modulus and 24. This uses the [same rule as for 330](../m396/README.md). For 336 an assigned octant restricts this maximum to $x\equiv1\pmod3$ and $x\equiv 2r\pmod8$. Both 240 and 420 keep every address.

## Comparison

The digit of 60 modulo 5 is the common digit $G$ of 70 and 210. Apply [case G](../g333/README.md#three-alternatives) throughout. In the mixed loss for region 0 omit 70 on the odd half, where it is covered by 60. Use binary depth two for 70 on whole tests of that region and omit it on tests contained in the odd half. The high and pure bounds retain the actual address. Keep the [support bound for unlisted labels](../tail355/README.md) and the [double event](../join210/README.md#suppressing-two-targets-with-a-common-digit) at 70 and 210 in region 1.

Use [the physical lengths for 180 and 270](../double1111/README.md#widths-for-the-two-ternary-marks). In case `even` alone add the [individual length of 336](../mark336/README.md#the-octant-of-336-in-011) at 7 before sorting the high and pure coefficients. In region 1 this gives

```math
 7b=1+[y\equiv0\pmod3]+[q\text{ even}]+[q\equiv0\pmod8]+[q\equiv r\pmod8].
```

Here $y$ numbers the ninths and 126 occurs on $y\equiv0\pmod3$. On $G$ the two targets give an additional $2/7$. Use the usual discount capped at $1-\gamma_7/7$. No distinctness of the digits of 336 and the other labels at 7 is needed. The [width audit](../double1111/form.py) checks all nine possible positions of 270 and all three thirds of 180 subject to their prescribed relation.

## Verification

The [checker](confirm.py) checks the split on 5,184 address combinations. The [replay](replay.txt) uses four weight vectors in 14 comparisons with 1,418 regional tests, 362 double events and 514 width checks. The smallest normalized margin multiplied by $10^{15}$ and rounded down is **5,826,866,421** in `111` with 336 outside the even half of region 1 and both 198 and 330 in region 1.

Use the [two external inputs](../choice389/README.md#replay) and run here.

~~~sh
python3 -Bu confirm.py "$NOTE25" "$UPDATE"
~~~

The flags `--fast --paired` enable the optional accelerators. Add `--cross` to compare the altered mixed prices with the Python calculation.

## Transfer to three other grids

The [diagnostic](diagnose.py) applies the four vectors to `555D`, `333T` and `555T` under the same assumptions of `1111-ESL`, position `110` or `111` and digit $G$ at 60. Each grid retains 81 rows in both large regions. The low prices and the signed totals are recomputed for the chosen grid.

The [signed margins](diagnose.txt) give a conditional consequence in `333T`. In either position the cases `N` and `YN` have positive margins, so **198 and 330 must both belong to region 1**. The smaller of the four positive margins on the same scale is 108,186,874,567. The other 38 comparisons give negative margins and leave their cases undecided. This transfer assumes the digit of 60 explicitly, independently of the result for `333D`.

~~~sh
python3 -Bu diagnose.py "$NOTE25" "$UPDATE"
~~~

## A comparison in 333T with no assumption on the digit of 60

Assume [the same frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even. Suppose the tuple is `333T`, the orientation is `1111`, 112 is in the half of 28 and 352 is absent or on the small parity. Leave 448 unrestricted. Then the following statements hold.

* **198 belongs to region 1** whenever 180 occupies the odd half of either large region or lies in a small region.
* **330 also belongs to region 1** whenever 180 occupies the odd half of region 1 or lies in a small region.

For the first conclusion use the weights in `N` above on positions `010`, `110`, `111` and `300`, where `300` denotes either small region. For the second use `YN` on the last three positions. Thus in `300` the two comparisons correspond to `SN` and the part of `SY` with 330 outside region 1 in the [original partition](../double1111/README.md#partition). In `010` the physical singleton sum at 5 on quarter 1 of the third of 180 is $1088/1000$. Use the ordinary credit for its excess above one.

Use [the same mixed, high and pure bounds](../double1111/README.md#widths-for-the-two-ternary-marks) with 70 charged in full throughout region 0. No condition on the digit of 60 is used. Retain the support bound for unlisted labels. A missing 198 or 330 is allowed outside region 1. Removing a redundant class at either modulus preserves the assumptions, so each forced class has a private point.

The [seven comparisons](free333.txt) use 542 regional tests, including 182 double events. Their minimum normalized margin on the same scale is **25,331,532,451**. The [verifier](free333.py) takes the same inputs and permits the two acceleration flags.

~~~sh
python3 -Bu free333.py "$NOTE25" "$UPDATE"
~~~
