# The placement of 180 in 553D at orientation 1111

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even. **The cases `553D-1111-ELL` and `553D-1111-ESL` are impossible.** We leave 240 and 420 unrestricted. The [orientation and parity codes](../double1111/README.md) put 270 in the region of 42, 112 in the half of 28 and 448 on the large parity.

Use the [two disjoint pairs](../extend355/pairs.md). The six entries of `553D` are $(5,5,3,3,3,0)$ in the order 108, 162, 486, 96, 192, 256. Apply [the simultaneous deletions](../extend355/README.md#proof-of-the-comparison). Region 5 loses twelve rows to 108 and 162, leaving 42 of width 48. In region 3 discard a widest row for 486, then twelve columns per remaining row for 96 and 192. Retain 26 rows of width 36 and 27 of width 4. These counts also suffice when 486 misses the wide rows, since an extra wide row can be trimmed to width 4. Both large regions keep 81 rows of width 128 before binary subdivision. Charge 256 at one address on the large parity.

Use [the eight cases and physical lengths](../double1111/README.md#partition) separately for each parity of 352. The third of 180 is compared to the ninth of 270 when both are in region 1. When 180 occupies a small region, split by whether 198 is in region 1. Keep the [support correction for the unlisted moduli](../tail355/README.md) throughout. At a large-region test the discount on a class prime to 5 uses the minimum over the physical octants and rows before any sorting. This is the first entry in the innermost binary strip, since sorting takes the least octant and then the least row. Hence the same pointwise density bound holds for every compatible residue of the unlisted modulus.

## Verification

The [verifier](confirm.py) recomputes all prices on the new geometry. It reuses six weight vectors from [551D](../double1111/551D/) for the codes `010`, `100`, `101` and `SN`. For `000`, `110`, `111` and `SY` it uses six new vectors. The codes `110` and `111` share a vector but use their respective prices, as do `100` and `101`. The [sixteen comparisons](replay.txt) use 1,696 regional tests, counting each use, with 688 double events and 500 sets of widths. The smallest normalized margin times $10^{15}$ rounded down is 23,290,794,474.

Run the following command here with [the two external inputs](../choice389/README.md#replay). The flags `--fast --paired` enable the optional integer accelerators.

~~~sh
python3 -Bu confirm.py "$NOTE25" "$UPDATE"
~~~
