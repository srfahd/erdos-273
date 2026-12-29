# The classes at 60 and 28 differ modulo 4

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In the original coordinates the class at 60 differs from that at 28 modulo 4. In particular these two classes are disjoint.

## Proof

Suppose 60 agrees with 28 modulo 4. The [restriction on 40 and 100](../end1110Y/README.md#conditional-theorem) then puts 40 in the opposite half and both 100 and 112 in the half of 28. Thus the first three orientation digits are `100` and 112 has code E. By [the location of 270](../small270E/README.md#conditional-theorem), 270 is present in the progression modulo 6 of 30 or of 42. Write $R_0,R_1$ for these progressions respectively. The [large-region comparisons](../large100F/README.md) force 270 into $R_0$ and 198 into $R_1$.

It remains to exclude `1000Y`. Use the same [physical lengths and prices](../large100F/README.md#proof) as for `1000N`. In particular 270 contributes on its ninth of $R_0$, the additional length of 112 is counted in octant zero and the full mixed price of 70 is kept in $R_0$. No physical length of 198 is used. Change the maximum charge at 198 to the sum of its weighted prices on the tests meeting transformed address $4$ modulo $\gcd(198,24)=6$. This is its only admissible address since 198 belongs to $R_1$.

Leave 448 unrestricted. In `330T` also leave 352 unrestricted. In each of the other eight tuples check both parities of 352, allowing either nominal parity if 352 is absent. The [seventeen positive margins](replay.txt) contradict the nonpositive bound required of a cover. This excludes the last case and proves the difference modulo 4. Disjointness follows since $\gcd(60,28)=4$.

## Verification

The [verifier](verify.py) checks 1,672 regional tests, including 636 double events. The minimum normalized margin multiplied by $10^{15}$ and rounded down is 5,704,371,758. The [independent expansion](../full331/audit.py) checks 257 sets of widths. The third column of each output row is the restriction on 352. A permits either parity, L selects the transformed large parity and S the small one.

Use [the external inputs](../choice389/README.md#replay) and run from this directory. The [optional accelerators](../digit210/README.md#exact-checks) are selected by adding `--fast --paired`.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
