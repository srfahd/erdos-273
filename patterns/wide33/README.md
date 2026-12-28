# The wide residue of 108 and 162 in region 3

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even. Use [the transformed regions](../routes389/README.md#proof). **If 108 and 162 both lie in region 3, their original residues agree modulo 9 and differ modulo 27.** Both use the unique wide residue of region 3 modulo 9. There is no condition on 192, 256 or 486.

By [the location result](../opposite/locations.md#conditional-theorem), 96 lies in region 5 and both 108 and 162 have private points. Their original residues are even. A private point of either class must be 2 modulo 4 since 0 modulo 4 is covered by the frame. If they agreed modulo 27, every private point of 162 would belong to 108. Thus the residues differ modulo 27. In fact the two classes are disjoint, since their moduli have greatest common divisor 54.

## One comparison for both labels

In the [frame grid](../routes389/audit.py), region 3 has 27 wide rows of width 48 and 27 narrow rows of width 16, at resolutions 243 and 256. The wide rows all belong to a single residue modulo 9. The ternary relabeling preserves congruence modulo 9 within this region. Each label has a private point, so its rows must be wide or narrow. Remove the nine rows of 108 and the three of 162.

Suppose that at least one of the two uses narrow rows. At most nine wide rows are removed. There remain 42 rows, including at least 18 wide ones. Keep 48 columns on 18 wide rows and 16 on each of the other 24 rows. Region 5 starts with 54 rows of width 48. Deleting the columns of 96 costs at most eight on each row, so keep 40 columns on all 54. Keep all 81 rows of width 128 in each large region. The four areas in region order 0, 1, 3, 5 are 10368, 10368, 1248 and 2160.

These lists define the comparison `33XR`. Remove only 96, 108 and 162 from the pure prices. In particular 486, 192 and 256 retain their full choices of address. For every retained pure modulus $m$ and each test with retained widths $w_i$ in decreasing order, bound its area by

```math
\frac{\sum_{i\le 243/\gcd(m,243)}
\min(w_i,256/\gcd(m,256))}
{\operatorname{lcm}(m,256\cdot243)} ,
```

where missing widths are zero. This bounds the number of compatible rows and columns for one address, as in the [earlier width calculation](../extend355/widths.md#proof). The same retained widths enter demand, the mixed comparison and the high bounds.

Use the [fourteen orientations and prices](../extend355/README.md), including the [overlap correction](../t355/joint.md#recovering-the-overlap-at-5) for `1110`. In `1010Y` use `S` for 112 on the small parity and `LL`, `LS` for 112 on the large parity with either parity of 352. In every other orientation the suffix `A` leaves both free. There is no restriction on 448. The verifier checks the multiplicity at every address. The positive margins contradict the assumed narrow placement.

## A consequence by exchange

Suppose 108 and 162 occupy region 3. If 486 is absent or does not use the wide residue of that region, the private points of 162 occupy at least two lifts modulo 486. Otherwise place 486 on their only lift and place 162 over the old 486, omitting 162 if 486 was absent. The old classes were disjoint, so the resulting classes still cover. The necessity and destination of 162, or the wide-residue conclusion just proved, give a contradiction. This uses the result that [108 and 162 must share a region](../extend355/README.md#conditional-theorem) together with the preceding comparisons.

## Reproduction

Run [the verifier](replay.py) from this directory with [the two external inputs](../choice389/README.md#replay). Append `--fast --paired` to use the [integer accelerators](../digit210/README.md#exact-checks).

~~~sh
python3 -Bu replay.py "$NOTE25" "$UPDATE"
~~~

The [replay](replay.txt) checks 16 certificates with 1,566 tests, including 571 double events, 1,022 distinct price requests and 750 sets of widths. The smallest normalized margin is 10218577669 in units of $10^{-15}$.

A [separate comparison](ten16.md) locates the binary columns of 96 and 192 in region 3.
