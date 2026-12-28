# Locating 192 and 486 when 162 is beside 108

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even. Use [the six destinations](../opposite/locations.md#conditional-theorem) in the order 108, 162, 486, 96, 192, 256.

* **If 192 is outside the region of 96, then 486 has a private point and lies in the common region of 108 and 162.**
* **If 192 is in the region of 42, then 256 has a private point and has odd original residue.**

Indeed, let $x$ be the [common small region](README.md#conditional-theorem) of 108 and 162. The region of 96 is $8-x$. If 192 is in $x$, the [previous result](../opposite/locations.md) forces 486 into $x$. Otherwise, outside the region of 96 only region 1 remains for 192. In that case the earlier comparisons require 486 in $x$ unless 256 is on the small parity and 486 is in region 1 or $8-x$. They also exclude 486 in region 0.

We exclude all six assignments $(x,x,z,8-x,1,3)$ for $x=3,5$ and $z=1,3,5$. Thus 192 in region 1 requires 256 on the large parity. A missing or redundant 256 could receive small parity. Likewise, whenever 192 is outside the region of 96, a missing or redundant 486 could be assigned to region 0. This proves both private-point assertions.

## The six comparisons

The names end in `W`. The [verifier](confirm.py) uses the [same partition](README.md#proof-of-the-comparison) as for `T`. Drop the nine, three and one widest rows for 108, 162 and 486 in their respective regions. Drop eight columns per row in $8-x$ for 96 and one in each small region for 256. **Keep 192 in the price list.** It is in region 1, which has $n=81-[z=1]$ complete rows. Its single transformed address modulo 24 is one of 4, 10, 16 and 22. In a compatible test it can occupy four columns per row. Apply the pure discount at binary rank 4 with the mean over the retained rows, since 192 is divisible by 3 but not by 9. Take one maximum after summing all the charges for that address.

The region of 30 keeps 81 rows, so the [44-unit correction](../t355/joint.md) applies as before. In `E` use [the length of 112](../t355/aligned/README.md). Each row of the table gives the number of excluded cells of the partition, followed by the minimum normalized margin times $10^{15}$ rounded down.

| Tuple | Files | Tests | Cells out of 168 | Minimum |
|---|---:|---:|---:|---:|
| [331W](331W/replay.txt) | 21 | 1,973 | 168 | 1,476,261,756 |
| [333W](333W/replay.txt) | 45 | 3,900 | 166 | 21,005,568 |
| [335W](335W/replay.txt) | 25 | 2,319 | 168 | 612,155,660 |
| [551W](551W/replay.txt) | 17 | 1,534 | 168 | 8,694,693,790 |
| [553W](553W/replay.txt) | 19 | 1,695 | 168 | 4,514,424,503 |
| [555W](555W/replay.txt) | 47 | 4,057 | 166 | 991,047,357 |

## The last four cells

For each of `333W` and `555W` the exceptions are `1010Y-ESL` and `1010Y-ESS`. We use a shorter version of the [comparison at 70](../fine70/README.md). In the ninth of 270 in region 0, on the even half of $q$, the sum of singleton lengths at 5 is $106/125$. A wasted length of $1/25$ gives the same saving as in H0 there. All four margins in this case are positive. Therefore the digits of 10, 30, 60, 270 and 150 are all different. Here the last label occupies only a fifth of its digit but would waste its full length if it met a whole digit.

Since 60 is in the half of 28, the [private point of 70 in this half](../more70/README.md) shows that the common digit $G$ of 70 and 210 differs from the digit of 60. It also differs from those of 10 and 30. Thus **either 270 or 150 has digit $G$**.

* In the former case use [72 of 81 rows](../fine70/README.md#when-270-has-digit-g) for 70, replacing one sixth of the mixed calculation by the comparison with ternary depth two for that label.
* In the latter case use only 150 to shorten the event of 70 on the axis at 5. For $1000\delta_5\le448$ its mass is at most $4\gamma_5/25$. As in [the two endpoint calculation](../fine70/README.md), take the ordinary mixed calculation with weight $3/4$ and the one with depth two at 5 for 70 with weight $1/4$. Use the same weights on every half or quarter, regardless of the digit of 100. At larger caps keep the ordinary prices.

The [additional replay](../fine70/W/replay.txt) gives positive margins for all twelve comparisons with 1,496 regional tests. Its minimum in the same units is 949,073,528. This completes the proof.

## Reproduction

Use the [same inputs and optional flags](README.md#reproduction).

~~~sh
for grid in 331W 333W 335W 551W 553W 555W
do
  python3 -Bu confirm.py "$NOTE25" "$UPDATE" "$grid"
done
python3 -Bu ../fine70/replay.py "$NOTE25" "$UPDATE" --vertical
~~~
