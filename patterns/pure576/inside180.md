# The third of 180 misses the ninth of 270

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In `333D` and `555D` with orientation `1010Y`, **180 and 270 differ modulo 9**.

By [the location of 180](whole180.md), both 180 and 270 lie in region 0. Denote by $T$ the third of its rows selected by 180 modulo 9, and by $Y$ the ninth selected by 270 modulo 27. Equality modulo 9 means $Y\subset T$. In the [position codes](../third180/README.md#the-nine-positions), this gives `000` if 180 uses even $q$ and `010` if it uses odd $q$, with $x=2q$ on the large parity.

## Computation on both tuples

Use [the same domains and prices](whole180.md#comparisons), keeping both full charges at 432 and 576. Leave 240 and 420 unrestricted. By [the location of 336](../all336/README.md), it lies in region 1 with even $q$ in **both** tuples. For each of its four octants $s=0,2,4,6$ use the physical lengths at 7 in region 1 and the address restriction $r\equiv2s\bmod8$ of that comparison. As before maximize each high and pure coefficient after sorting over the nine choices for the ninth of 378.

At 180 keep its fixed address modulo 12. In region 0 add $1/5$ to the sum of singleton lengths at 5 on $T$ in the chosen half. Use the full price of 70. There is one further split, only in `333D-010-ESS`.

* If 750 lies in region 0, restrict its weighted price to this region and include its physical length there. Since $750=2\cdot3\cdot125$, the increment is $1/125$ everywhere in the region. Use the increased sum in the mixed discount, the high and pure bounds and the credit for excess over one.
* Otherwise maximize its charge over regions 1, 3 and 5, with no added length. Absence can be charged at a nominal address in this set.

Write $d=8$ in the first of these two cases and $d=0$ everywhere else. On $Y$ in `000`, the even half has nominal sum $(1048+d)/1000$ from 10, 30, 60, 150, 180, 250, 270 and any marked 750. On $Y$ in `010`, quarter 1 has sum $(1088+d)/1000$ from 10, 30, 40, 100, 150, 180, 250, 270 and any marked 750. All other cells have sum at most one. For each region 0 test with cap $i/1000$ at 5, let $f$ be the fraction of its octants in the specified half or quarter. The [verifier](inside180.py) checks that the additional demand per unit of area is exactly

```math
\frac{(48+d)f}{9(1000-i)}\quad\text{or}\quad
\frac{(88+d)f}{9(1000-i)},
```

respectively, from the [ordinary excess bound](../oct240/README.md#changes-to-the-comparison). Every test uses the same physical placements for all its bounds.

## Verification

The [34 vectors](inside180/) distinguish both tuples, both codes, the four parity strings and the two quarters $s\bmod4$, with a second vector for each quarter in the split case. The [replay](inside180.txt) checks all four actual octants, recording `X` for unrestricted 750, `0` for 750 in region 0 and `135` for the complementary case. The 68 positive comparisons use 7,154 regional tests including 2,582 double events. The minimum normalized margin, multiplied by $10^{15}$ and rounded down, is **4,247,935,491**.

Use [the external inputs](../choice389/README.md#replay) and run from this directory. The optional flags `--fast --paired` select the integer accelerators.

~~~sh
python3 -Bu inside180.py "$NOTE25" "$UPDATE"
~~~
