# The positions of 196 and 396 in 333T-ESL

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In the original coordinates suppose that 40 and 100 differ from 28 modulo 4. In `333T-ESL` **196 agrees with 28 modulo 4**. Moreover, **if 180 lies in the progression of 42 modulo 6, then 396 differs from 28 modulo 4**.

## Proof

Use [the placement of 750](../away750Y/README.md) in region 0 and [the two codes](../next180Y/transfer.md) for 180. Both 196 and 396 have [private points](../parityY/README.md). In the [comparison with two leaves in region 0](../move600Y/README.md#credit-on-the-odd-half-of-region-0) leave 400 and 600 unmarked and unrestricted and use the maximum charge at 336 over the two positions 4 and 16 modulo 24. Use no physical length at 336. In all steps retain ordinary mixed prices, including the shortened support of 70 in region 0 and the grouped event in region 1.

First take the two alternatives to agreement of 196 with 28, for each code. On the small parity maximize the charge of 196 over the two odd transformed addresses modulo 4. On the large parity $x=2q$ test the odd half of $q$, taking address 2 modulo 4. In this last case include $1/49$ in the singleton sum at 7 on the odd half of both large regions because $196=4\cdot49$. Use it before sorting in all high and pure bounds. The four margins are positive. Thus the address is zero, giving the first assertion.

In `110` use this address and mark $1/49$ on even $q$ in both large regions. By [the location result](../loc1110Y/README.md) the only addresses for 396 are 4 and 10 modulo 12. Suppose it agrees with 28 modulo 4. Take the charge at address 4, subtracting its difference from the previous maximum over **these two addresses**. Since $396=4\cdot9\cdot11$, add $1/11$ in the singleton sum at 11 in region 1 on even $q$ in a third $H$. For each of the 81 relative placements of the third of 180, the ninth of 378 and the third of 198, take all three choices of $H$. Compute the binary band means and ternary order statistics for each placement before maximizing the high and pure bounds. This gives another positive margin. Every positive margin contradicts the required nonpositive bound for a cover, proving the second assertion.

## Reproduction

The [verifier](verify.py) uses the [common calculation](../move600Y/verify.py) with the added third for 396. Its [five comparisons](replay.txt) use 379 regional tests, including 123 grouped events. The minimum normalized lower bound rounded down at scale $10^{15}$ is **4,479,881,322**. Columns give the code, position at 196 ($-1$ for small, otherwise the half of $q$), half at 396 ($-1$ for either), tests, grouped events and margin.

Run here with [the two external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the accelerators. Use `--cross` together with those flags to verify the altered mixed prices in Python.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
