# Locating 240 in code 001

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In the original coordinates suppose that 40 and 100 differ from 28 modulo 4. In `333T-ESL` suppose 180 lies in the progression of 30 modulo 6 (region 0). Then **240 also lies in region 0 and differs from 28 modulo 4**.

By [the comparison at 180](../next180Y/transfer.md) the code is `001`. By [the even octant calculation](../short240Y/README.md) it suffices to exclude a position outside region 0. The [private point of 240](../parityY/README.md) prevents its class from lying in the progression of 6.

## Proof

Use [the common calculation](../short240Y/README.md#common-calculation) in `001` with 196 on even $q$, 396 in region 1 with its half free, and 600 unmarked. Keep the two credits in region 0 unchanged. Take each of the four even octants $j$ of 336 in region 1. Use $p=1,3$ for the odd octant of 400. The cases $p=5,7$ are covered by the [same exchange](../short240Y/README.md#exhaustion), now acting simultaneously on 240 if it is in the same quarter. We enumerate all octants of 240 for each representative of 400.

For 240 on the small parity use the maximum price over odd transformed addresses modulo 24 in the small regions. Include no physical length. In region 1 take each octant $a$ separately with price at the address congruent to 1 modulo 3 and $2a$ modulo 8. Add 200 thousandths to the singleton sum at 5 on that octant before computing the mixed discounts and high and pure bounds. There is no excess there. All 72 margins are positive, contradicting the nonpositive bound required of a cover.

## Reproduction

The [verifier](verify.py) uses seven files and [6,464 tests](replay.txt), including 1,784 grouped events. The minimum normalized lower bound rounded down at scale $10^{15}$ is **141,749,170**. After the code and $j,p$ come the two unused marks of 600 and 396, position of 240 ($-1$ for small or $10+a$), the ordinary comparison X, tests, grouped events and margin.

Run here with [the two external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the accelerators. Use `--cross` together with those flags to verify the altered mixed prices in Python.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
