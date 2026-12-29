# Forcing 336 into the half of 28 in 1010Y

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In orientation `1010Y` write $R_1$ for the progression of 42 modulo 6. The half of 28 consists of the integers agreeing with 28 modulo 4.

In [all nine tuples](../thirds0103/status.md#counting-the-remaining-assignments), **336 has a private point and lies in the half of 28 in $R_1$**. Also **112 has a private point in $R_1$**. The residues at 112 and 336 each differ from both 28 and 42 modulo 7.

## Proof

The [comparison in 333D](../pair330/README.md#regional-comparisons) proves the result there. Use the same domains and ordinary comparison in the eight other tuples. Keep [330](../pair330/README.md#conditional-theorem), [378](../marks378/README.md#conditional-theorem) and [396](../all396/README.md#conditional-theorem) in region 1. No restriction on 336 from those results is needed.

Suppose 336 is absent or outside the required half of region 1. As in the comparison in `333D`, the [location of 112](../allT/README.md#conditional-theorem) leaves ELL, ELS, ESL and ESS at 112, 352 and 448. For `333T` and `335T` in ELL or ESL, split the possible regions of 336 into two sets, `013` and `5`. In all other cases use `0135`. When region 1 is allowed, only its half opposite 28 is under consideration. A missing class can be assigned a nominal address in one of the indicated regions.

In each regional comparison keep the full stored order. Restrict the maximum for 330 to region 1. Omit the final prices of 378 and 396 in all other regions. Omit the final price of 336 in every region outside the indicated set and in every test confined to the half of 28 in region 1. In transformed coordinates $x=2q$ the latter tests are at depth 2 with even $q$ or depth 3 with $q=0,2$ modulo 4. Every omitted price is for a label that cannot meet that test, so the [sublist bound](../rederive339/README.md#compression-and-one-hand-calculation) applies. Keep the [support bound for unlisted labels](../tail355/README.md).

In `331T`, `333T`, `335T` and `555T` apply the [split H1 and G270](../pure576/README.md#split-in-1010y). Region 0 retains all 81 rows in these tuples, including `331T` where the shorter region is region 1. Each split uses a single vector for both alternatives. In `335T` use the vectors labeled `333T`, with all prices recomputed on the actual tuple. The other seven tuples have their own files. All comparisons have positive margin. Removing a redundant class at 336 would preserve every hypothesis used in these comparisons, which proves the private-point assertion.

The [exchange with 112](../pair330/README.md#regional-comparisons) now works in every tuple. If 112 has no private point in $R_1$, put 336 on the unique lift of 112 in region 0 and put 112 over the former 336. This covers all integers because the old classes are disjoint, and the change preserves the tuple and orientation but puts 336 in a forbidden region. Both 112 and 336 must therefore have private points in $R_1$ in the half of 28. Agreement modulo 7 with either 28 or 42 would rule this out.

## A second exchange at 112

Suppose 448 is absent or its residue agrees with that of 336 modulo 112. Then **the private points of 112 in $R_1$ occupy at least two residues modulo 64**.

Indeed, the old 336 and any such 448 are disjoint from the old 112. If one residue modulo 64 sufficed in $R_1$, its intersection with the old 112 would be a single class modulo $\operatorname{lcm}(64,112)=448$. Put 448 there, put 336 on the lift of the old 112 in region 0, and put 112 over the former 336. This last placement also covers the former 448 if present. All nonprivate points of the old 112 remain covered by unchanged classes. These replacements are allowed since 113, 337 and 449 are prime. The new cover still has orientation `1010Y` in the same tuple and contradicts the required location of 336.

## Verification

The [verifier](verify.py) checks the region partitions, orders, prices and margins with exact arithmetic. The [transcript](replay.txt) uses 30 vectors in 56 comparisons with 5,486 regional tests, 1,818 double events and 304 width checks. The minimum normalized margin rounded down at scale $10^{15}$ is 7,632,921,579.

Use [the external inputs](../choice389/README.md#replay) and run in this directory. The optional flags `--fast --paired` enable the integer accelerators.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
