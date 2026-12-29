# The even half of region 0 in 555D-1111

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even. **In `555D-1111-ELL` and `555D-1111-ESL` the label 180 cannot occupy position `000`.** This is the even half of region 0 in the [partition of the addresses of 180](../double1111/README.md#partition). Neither 240 nor 420 is restricted.

Suppose 180 occupies that position. Use [the digit comparisons in 555D](../all1111/twin.md). The labels 10, 30, 40 and 60 have distinct digits modulo 5. The digit of 60 is the common digit $G$ of 70 and 210. The classes at 100 and 150 use distinct lifts of the last digit modulo 25. The digit of 180 is different from $G$ and from those of 10 and 30.

Apply the [count of forbidden residues modulo 25](../case000/README.md#a-sharper-upper-bound-off-the-common-digit) throughout. The physical lengths in both large regions are identical to the ones there because both retain 81 rows of width 128 before binary subdivision. The same [seven alternatives](../case000/README.md#addresses-and-comparisons) for 198, 330 and 336 apply for each parity string.

Only the small regions use different shapes. For `555D` the six destinations in the order 108, 162, 486, 96, 192, 256 are $(5,5,5,3,3,0)$. By [the simultaneous deletions](../extend355/README.md#proof-of-the-comparison), remove the thirteen widest rows for 108, 162 and 486 in region 5. This leaves 41 rows of width 48. In region 3 remove twelve columns for 96 and 192 per row. Retain 27 rows of width 36 and 27 of width 4. Use a single address for 256 on the large parity.

## Verification

The [verifier](confirm.py) calls [the same checker](../case000/confirm.py) with these shapes, the two parity strings and eight new weight vectors. The [14 comparisons](replay.txt) use 1,448 regional tests, including 494 double events, and 565 sets of widths. The smallest normalized margin multiplied by $10^{15}$ and rounded down is **14,100,593,340** in `ESL` with 336 at octant 2, 4 or 6 of region 1.

Use [the two external inputs](../choice389/README.md#replay) and run from this directory. The optional flags `--fast --paired` enable the integer accelerators. Add `--cross` to recompute the altered mixed prices in Python.

~~~sh
python3 -Bu confirm.py "$NOTE25" "$UPDATE"
~~~
