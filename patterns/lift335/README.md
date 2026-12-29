# The placement of 180 in 335D at orientation 1111

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even. **The cases `335D-1111-ELL` and `335D-1111-ESL` are impossible.** We leave 240 and 420 unrestricted. The [orientation and parity codes](../double1111/README.md) put 270 in the region of 42, 112 in the half of 28 and 448 on the large parity.

Use [the two disjoint pairs](../extend355/pairs.md) and [the row deletions](../extend355/README.md#proof-of-the-comparison). The six entries of `335D` are $(3,3,5,5,5,0)$ in the order 108, 162, 486, 96, 192, 256. In region 3 discard the twelve widest rows for 108 and 162, leaving 15 of width 48 and 27 of width 16 by the [common wide residue](../wide33/README.md). In region 5 discard one row for 486, then twelve columns per remaining row for 96 and 192. This leaves 53 rows of width 36. Both large regions keep 81 rows of width 128 before binary subdivision. Charge 256 at one address on the large parity.

Apply [the eight cases and physical lengths](../double1111/README.md#partition) separately for each parity of 352. In region 1 compare the third of 180 to the ninth of 270 and include all possible positions of the third of 126. When 180 occupies a small region, split by whether 198 is in region 1. Keep the [support correction for the unlisted moduli](../tail355/README.md) throughout. At a large-region test the discount on a class prime to 5 uses the minimum over the physical octants and rows, as in [331D](../lift331/README.md).

## Verification

The [verifier](confirm.py) checks all sixteen cases with twelve weight vectors. In each parity case both `110` and `111` use the same vector, as do `100` and `101`. The two comparisons in each pair use prices calculated on their respective physical grids. The [exact replay](replay.txt) uses 1,712 regional tests, counting each use, with 696 double events and 506 sets of widths. The smallest normalized margin times $10^{15}$ rounded down is 29,282,368,121.

Run the following command here with [the two external inputs](../choice389/README.md#replay). The flags `--fast --paired` enable the optional integer accelerators.

~~~sh
python3 -Bu confirm.py "$NOTE25" "$UPDATE"
~~~
