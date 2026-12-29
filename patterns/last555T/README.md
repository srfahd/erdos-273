# Excluding 555T in 1111 by marking 396

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. If the original residues at 40 and 100 differ from that of 28 modulo 4 and 270 lies in the progression of 42 modulo 6, **only `333T` remains**. In particular 108, 162 and 486 must be in region 3, 96 and 192 must be in region 5, and 256 must have even original residue.

## Reduction

Use [the forced residue of 60](../twins1111/README.md). It suffices to exclude `555T` with 180 in position `000` and digit case F for each parity string at 112, 352 and 448. Retain the same 81 rows in each large region and all the physical bounds of F. In region 0, the progression of 30, 60 covers 70 on odd $q$, with transformed coordinate $x=2q$. The two children at 100 and 150 are distinct modulo 25 in the fifth digit. The count outside the digit of 60 continues to ignore 400 and 750.

## Partition

Start with [the refinement by 750 and 400](../even1111T/README.md#addresses). Either 750 is outside region 0 (including absence), or it is in region 0 and 400 is small or absent or in one of eight large octants. For the latter eight use the same octant of 400 in both regions. Their physical sums at 5 gain $1/25$ in the marked octant. A 750 in region 0 contributes $1/125$ there. Use both marks in the mixed discounts and high and pure bounds. Keep 196, 240 and 420 unrestricted.

When 400 is in an odd octant and the string is ELL or ESL in this split, use [the five positions of 336](../odd1111T/README.md#the-split-at-336). The outside position includes absence. On the other four positions put 336 on the chosen even octant in region 1, the progression of 42. Add its length $1/7$ there.

For these last four choices in ESL also fix the half $h=0,1$ at 396. This label [occurs in region 1](../loc1111/README.md). Since $396=4\cdot9\cdot11$, its individual length at 11 is $1/11$ throughout one third of the rows on that half. For the physical high and pure estimates on ninth $y$ use

```math
 11c=2+[y\equiv t_{198}\bmod3]+[q\equiv h\bmod2,\ y\equiv t_{396}\bmod3].
```

Take all three choices of $t_{396}$ independently of the third of 198 and the ninths of 270 and 378. These are individual lengths, so digit coincidences need no exception. Compute the [sorted bounds](../odd1111T/README.md#further-physical-lengths-in-region-1) before maximizing over the marks. In comparisons with free half drop the final summand. In all comparisons keep the mixed price of 396. Its two possible transformed addresses in region 1 modulo $\gcd(396,24)=12$ are 4 and 10. For the fixed half use the price summed at $4+6h$ instead of the larger of these two sums. This makes just one restriction to its charge.

## Verification

The four strings and ten basic alternatives give 40 cells. Four cells in ELL are replaced by five comparisons each. Four in ESL are replaced by nine comparisons each. The [verifier](verify.py) checks all 88, recomputing the actual addresses when vectors are shared. The [transcript](replay.txt) uses 39 files, 8,988 regional tests and 2,663 double events. All margins are positive. The least normalized margin scaled by $10^{15}$ and rounded down is 1,893,773,199. This contradicts the assumed cover.

In the output, `None` for 400 denotes the case of 750 outside region 0, and $-1$ denotes small or absent 400. The value $-1$ for 396 leaves its half free. The address of 336 follows F, with `all` for unrestricted and $-2$ for outside the even half of region 1.

Run here with [the external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the accelerators. Add `--cross` to recompute the altered mixed prices in Python.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
