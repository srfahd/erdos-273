# Excluding 1011 on seven tuples

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. Suppose 40 and 100 differ from 28 modulo 4 and 60 agrees with 28 modulo 4. Write $R_1$ for the progression of 42 modulo 6. In any of

~~~text
333D  555D  330T  331T  335T  551T  553T
~~~

**there is no cover.** This comparison leaves `333T` and `555T` untreated.

## Proof

The [location of 270](../common180T/conclusion.md) gives `1011`. The [orientation comparisons](../allT/README.md#conditional-theorem) leave only E at 112. Use the [octant normalization and length of 112](../t355/aligned/README.md#additional-compulsory-length). Retain both parities at 352 and 448. In `330T` one vector for each choice at 352 works without restricting 448.

Suppose 198 lies in $R_1$ or is absent. In the [ordinary mixed charge](../join210/check.py), 198 has six possible positions since $\gcd(198,24)=6$. In transformed coordinates the region of a position $r$ modulo 6 is $3(r\bmod 2)+(r\bmod 3)$, so only $r=4$ belongs to region 1. Let $C_r$ be the sum of the weighted prices of 198 in all compatible tests at position $r$, before division by the integer price scale $S$. Replace the ordinary charge by subtracting

```math
\frac{\max_{0\le r<6} C_r-C_4}{S}.
```

An absent 198 may receive the nonnegative nominal price $C_4/S$. The calculation does not add any physical length for 198. Keep the [ordinary widths off the common digit](../full331/README.md#an-additional-discount-off-the-common-digit), the full mixed charge of 70 and the [support bound for unlisted labels](../tail355/README.md). In particular there are no location assumptions at 180, 330, 336, 378 or 396.

The [verifier](verify.py) checks the partition and a strictly positive margin in each comparison. This rules out the supposition. But [the comparisons in the other regions](../zero1011/README.md) force 198 in $R_1$. This proves the claim.

## Reproduction

The [transcript](replay.txt) covers 28 parity cells using 26 weight files with 2,340 tests, including 996 double events and 437 sets of widths. The least positive normalized margin, multiplied by $10^{15}$ and rounded down, is 1,047,849,806 in `555D-1011-ESL`.

Use [the external inputs](../choice389/README.md#replay) and run from this directory. The optional flags `--fast --paired` enable the integer accelerators.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
