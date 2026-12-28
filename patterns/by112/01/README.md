# Excluding geometry 01

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../../README.md#attribution-and-review-status)

Assume [the frame, twelve pairs and estimates](../../trim88/README.md#conditional-theorem) with 88 absent or even. **The classes at 162 and 486 cannot be assigned respectively to the progressions of 30 and 42 modulo 6.** This is [geometry `01`](../../rows103/README.md#the-remaining-word), with 128 nominal assignments.

Use the [calculation for `00`](../00/README.md), changing only the domain and recomputing the prices and weights. The class at 162 still costs three rows in region 0 but the class at 486 now costs one in region 1. This leaves 78 and 80 rows respectively, all of width 128. As in [the sorting rule](../../more210/README.md#changes-when-a-large-region-loses-rows) the ninth of 270, when specified in one of these regions, retains at least six or eight marked rows respectively. Use six rows for the excess in `1110`. Keep the same 16 cases, splitting `1010Y` and `1110Y` only by the parity of 112 and giving no extra discount for its presence.

The [replay](replay.txt) covers 1,388 tests in 16 certificates. The [audit](audit.txt) covers 726 sets of coefficients and counts 524 tests using the double event. The margins for `1010Y-L` and `1110Y-L` are respectively 2362553649 and 572666901 in units of $10^{-15}$. The second is the minimum over all 16 certificates, proving the exclusion.

Use the [two external inputs](../../choice389/README.md#replay) and run from this directory. The [optional accelerators](../../digit210/README.md#exact-checks) are selected by appending `--fast --paired` to the first command.

~~~sh
python3 -Bu ../check.py "$NOTE25" "$UPDATE" 01
python3 -Bu ../audit.py 01
~~~
