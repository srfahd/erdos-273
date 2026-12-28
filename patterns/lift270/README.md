# Binary quarters after locating 126, 198 and 270

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional statement

Assume the [twelve pairs, frame and external estimates](../trim88/README.md#conditional-theorem). Take word `0101000` with [placement F](../joint0003/README.md#joint-placements), so 150 is in region 0 and 100 and 250 occupy the large parity. We consider the following branches of the [whole-region calculation](../all270/check.py). The classes at 198 and 270 are in region 0 and the class at 126 is in region 1. The residues at 40 and 60 agree modulo 4.

**These conditions exclude all placements on the ten geometries** `330`, `333D`, `335T`, `35X`, `53X`, `550`, `553D`, `553T`, `555D` and `555O`. **On `333T` the residues at 40, 60 and 100 must agree modulo 4, with 28 and 88 in the opposite half.** Here 180 remains unrestricted.

## Exhaustion

Use the [transformed regions](../routes389/README.md#proof) and [binary quarters](../quarter66/README.md). Write $q=\lfloor x/2\rfloor\bmod 4$. By permuting binary digits put 28 in the even half of $q$ and 40 in quarter $s=0$ or $1$. Write $h$ and $p$ for the halves of 60 and 100. We have $s=h$. Thus the first three digits in the table give $s,h,p$. The fourth character describes 88, and the final `J` leaves 180 unrestricted.

| File suffix | Quarter of 88 | Geometries |
|---|---|---|
| `000JJ`, `001JJ`, `110JJ` | All four | All eleven |
| `1111J` | 1 | All eleven |
| `1113J` | 3 | All eleven |
| `111EJ` | 0 or 2 | All except `333T` |

For `111EJ` put 88 in quarter 0 by [interchanging quarters 0 and 2](../rows180/README.md#conditional-theorem). This fixes the half of 28 and the positions at 40, 60 and 100. It also preserves the deleted full ternary row in the two geometries with only 80 rows in region 0. No condition on the quarter of any other label is needed for this normalization.

## Prices

Use the [simultaneous deletions](../columns1100/README.md#simultaneous-rows-and-columns) in the two small regions. Keep 256 unrestricted in `330`, `550`, `35X`, `53X` and `555O`. Under suffix `D` it occupies the large parity and under `T` it is already removed. Under `O` exclude the small region opposite the first digit as a destination for 192. All listed prices use a single address modulo $\gcd(24,m)$ across compatible tests.

Use the [two discounts at 5 and 7](../rows180/README.md#a-second-discount-from-the-pair-flow). For $z=0,1$ the lower bound on the singleton length in thousandths is

```math
 A=208+240[z=0]+200[z=1,\ q\equiv h\bmod2]
   +40[q\equiv p\bmod2]+200[q=s]+200[z=0,\ \text{row of }270].
```

This uses 10 and 250, then 30 and 150, then 60, 100, 40 and 270. No contribution of 180 enters this bound. In region 1 the class at 42 contributes $1/7$ in every row, 28 contributes $1/7$ on the even half of $q$, and 126 contributes $1/7$ in one third of the rows. Use the resulting discount at 7 for the pure and high charges in this region. The [sorting rule](../rows180/README.md#from-physical-positions-to-prices) applies unchanged. In particular the mixed prices use only the discount at 5.

In `330` and `550` the deletion at 486 costs one of the 81 rows of region 0 modulo 243. Every surviving row has all binary columns before restriction to a half or quarter. Of the original nine rows of 270, at least eight survive. Retain the extra length of 270 on just eight, even if the deleted row falls elsewhere. Decreasing a compulsory length only weakens the discount. The 27 inner rows of ternary rank at least two can all use the smaller discount. For a fixed binary rank let $H_0,H_1$ be the sorted discounts without and with the extra length. On the outer 53 rows of rank one use $(45H_0+8H_1)/53$. The average over all rows is $(72H_0+8H_1)/80$. Where all 81 rows remain, the corresponding averages are $(45H_0+9H_1)/54$ and $(72H_0+9H_1)/81$. Pure labels divisible by 9 use the least saving among compatible row types. A pure label with $9\nmid m$ meets the same binary fraction in every retained row, so the full row average applies.

## Verification

The 65 files contain 5,527 regional tests, 9,443 shape inequalities, 13,510 increment inequalities and 6,259 signed coefficients. The [integer replay](replay.txt) and the [independent calculation](confirm.txt) give minimum normalized margins of 9241297145 and 9241297147 in units of $10^{-15}$, both in `333D-1113J`.

Use the [two external directories](../choice389/README.md#replay) and run here. The first command accepts `--fast` after both paths for the optional Note 25 helper. The second accepts `--fast` after the worker count for the [two-band implementation](../all270/signed.py) of the [independent integer accelerator](../loss0100/FAST.md).

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE"
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
~~~
