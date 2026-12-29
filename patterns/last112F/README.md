# Excluding agreement of 40 and 28 modulo 4

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In the original coordinates **40 differs from 28 modulo 4**.

## Proof

Suppose 40 agrees with 28 modulo 4. In all nine tuples the [regional restrictions](../loc198F/README.md) leave keys `0100Y` and `0110Y`. On the transformed large parity $x=2q$ use the [quarter comparison](../quarter112F/README.md). Then 28 is on even $q$, 40 is at $q=0\bmod4$, and 112 is at $q=2\bmod4$. Thus the charge address of 112 is 4 modulo 8. Use the same length $1/7$ at 7 for 112, now in octant 2, interchangeable with octant 6 within every tested binary support.

Use the positions of [330](../loc330F/README.md), [378](../loc378F/README.md) and [396](../loc396F/README.md) in region 1. In particular these comparisons apply to both keys with the quarter of 112 initially free. Take the weighted charges of 330 and 378 at address 4 modulo 6 and that of 396 at the better of addresses 4 and 10 modulo 12. Do not mark the physical lengths of 330 or 396.

### The ninth of 378

Keep the physical terms of the [quarter comparison](../quarter112F/README.md#high-and-pure-bounds), adding the length $1/7$ at 7 on the ninth of 378 in region 1, since $378=2\cdot27\cdot7$. This changes only the high and pure terms. Taking the third of 126 at zero, write $W$ for the ninth of 378 and $t$ for the third of 198 in that region. In region 1 the sums at 7 and 11 before overlap are now

$$
\begin{aligned}
7b&=1+[q\text{ even}]+[q\equiv2\bmod8]+[y\equiv0\bmod3]+[y=W],\\
11c&=2+[y\equiv t\bmod3].
\end{aligned}
$$

Use all 27 choices of $(W,t)$ and maximize each bound separately after binary sorting and ternary averaging. As before, in the 80-row case remove one copy of the least value of the relevant band before bounding the retained averages from above. Keep the physical length of 270 on its ninth in region 0 and retain all mixed prices as before.

### Completing the cases

Test both possible halves of 100 on each of the nine tuples. Separate the parities of 352 in both keys on `333T` and in `0110Y` on `555T`, allowing either parity if absent. Leave the address of 448 unrestricted throughout. All 21 margins are positive. Each contradicts the nonpositive bound required of a cover. This excludes the last quarter of 112 under the supposed agreement of 40 and 28.

## Verification

The [verifier](verify.py) uses 21 files with 1,707 regional tests, including 629 grouped events. The [transcript](replay.txt) reports the tuple, key, parity mark for 352 (`A` unrestricted, `L` large, `S` small), test and grouped event counts and normalized margin scaled by $10^{15}$ and rounded down. The minimum margin is **2,254,273,239**.

The [independent physical calculation](physical.py) clears the denominators at 5, 7 and 11 before computing each high and pure term. It expands the 81 ternary rows and tests both possible octants of 112 in each quarter. The [audit](physical.txt) checks 861 distinct parameter sets in the preceding three quarters and 560 in this one, a total of 2,842 octant checks including 948 with a missing row.

Run here with [the two external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the accelerators.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
python3 -Bu physical.py
~~~
