# Locating 198 and 270 on seventeen more grids

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional statement

Continue the [whole-region calculation for 0101000](../regions1000/README.md) under the [same assumptions](../trim88/README.md#conditional-theorem). This part covers the 348 deferred tuples **outside** `555T`. All are in placement F with 126 in region 1. We exclude six geometries and in the remaining eleven force both 198 and 270 into region 0 and the residues of 40 and 60 to agree modulo 4.

In each geometry subdivide by one of four regions for 198, one of four for 270 and the two relative halves of 40 and 60. As in the [preceding calculation at 270](../row270/README.md), read the suffix as these three choices in order. Here `S` permits regions 3 and 5, `X` permits all regions except 0, and `J` imposes no constraint. Assign absent classes a nominal small region. The extra length from 270 is used only when its class is present in the indicated large region. The comparison retains the existing prices of 126, 198 and 270 among the mixed labels. Each is charged only at an allowed location after summing all weighted tests.

The [enumeration](check.py) leaves just `000` in `330`, `333D`, `333T`, `335T`, `35X`, `53X`, `550`, `553D`, `553T`, `555D` and `555O`. It leaves no case in `331T`, `333O`, `335D`, `551D`, `551T` or `553O`. The 348 tuples had 11,136 extensions by the three choices. The [binary quarter argument](../lift270/README.md) takes up the remaining 332.

## Losing a row to 486

At a large region with 81 rows use the [one-row-in-nine comparison](../row270/README.md#one-ternary-row-in-nine). On a grid with 80 rows the same comparison applies with a change of weights. Let $L$ be the vector for ternary rank at least two and $H$ the vector for rank one on the 81-row grid. A class at 270 hits at least eight of the surviving rows. For a lower bound on the discount we may keep exactly eight. After sorting, the first 27 rows have no extra length. Each of the 53 outer rows uses the common discount

```math
H'=\frac{5L+48H}{53}.
```

Indeed let $U,V$ be the sorted vectors of the ordinary and augmented rows at one orientation. In 81 rows the inner sum is $27U$ and the total is $72U+9V$. In 80 rows the inner sum remains $27U$ and the total becomes

```math
72U+8V=8U+\frac89(72U+9V).
```

Apply the prefix bounds separately to the two terms. This gives $27L+5L+48H$ for the total. For a pure cylinder not divisible by 9 the adjusted mean is one tenth of the ordinary bound plus nine tenths of the 81-row mean bound. The minimum used for other pure cylinders and unlisted groups is unchanged. The [audit](audit.py) directly checks all binary prefixes at all 801 possible caps and all orientations for both row counts.

The `--signed` option reuses the [independent integer accelerator](../loss0100/FAST.md). Before clearing denominators the [event routine](signed.py) multiplies the discount by its rank multiplicity. For ternary rank one the multiplicity includes the factor 53 or 54 of outer rows. The new denominator is checked to be at most 2,000 and the total unsigned area at most $2^{15}3^9$ before scaling, so the same signed 128-bit bound applies. Without either acceleration option the program uses the [ordinary rational kernel](../row270/sieve.py).

## Verification

The 124 certificates contain 8,344 regional tests. The [first replay](replay.txt) and the [second replay](confirm.txt) give minima 427144170 and 427144172 at scale $10^{15}$. Use the [two external directories](../choice389/README.md#replay) and run here. The first command uses the optional Note 25 accelerator and the second uses the optional [mixed accelerator](../loss0100/FAST.md). Omitting the last flag gives the unaccelerated rational calculation.

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2 --fast
python3 -Bu check.py "$NOTE25" "$UPDATE" 2 --signed
python3 -B audit.py
~~~
