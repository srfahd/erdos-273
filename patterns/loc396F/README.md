# Locating 396 in the progression of 42

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In the original coordinates **396 has a private point and lies in the progression of 42 modulo 6**. Its digit modulo 11 differs from those of 22 and 66. Its residue differs from that of 198 modulo 198.

## Proof

Keep [the same 27 assignments and comparison rules](../loc378F/README.md#proof). The charges at 330 and 378 now both use address 4 modulo 6 in region 1. At 396 use the address modulus $\gcd(24,396)=12$. Sum the weighted prices separately at each address $r$ before taking the maximum over those with $3(r\bmod 2)+(r\bmod 3)$ in 0, 3 or 5. This covers absence or a location outside region 1, with a nominal address if needed. No extra physical length is used.

Each resulting lower bound is positive, contrary to the condition for a cover. Removing a redundant class at 396 would leave the frame and assumptions unchanged. Thus 396 has a private point, ruling out containment in 22, 66 or 198 since each divides 396. Agreement with 66 modulo 6 then gives the claimed difference modulo 11.

## Reproduction

The [verifier](verify.py) uses 27 vectors with 1,814 regional tests including 725 grouped events. The [transcript](replay.txt) lists tuple, key, tested regions of 396, regional and grouped counts, and normalized margin rounded down at scale $10^{15}$. The minimum is **20,944,242,790**.

Run here with [the two external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the accelerators.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
