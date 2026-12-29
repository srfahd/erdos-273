# Locating 112, 198 and 270 when 256 is odd

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even. Suppose the original residue at 256 is odd. Compare halves by agreement modulo 4 with the residue of 28. Write $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively.

* **112 has a private point and is odd.** If 40 is in the half opposite 28, then 112 is in the half of 28 and differs from 28 modulo 7.
* If 40 is in the half of 28, then 60 is in the opposite half.
* If 40 and 100 are both in the half opposite 28, then 270 lies in $R_0$ or $R_1$. Whenever it lies in $R_0$ under these hypotheses, 198 has a private point in $R_1$. If 60 is also in the half opposite 28, then **270 lies in $R_0$ and 198 lies in $R_1$**.

## Proof

By the [six-coordinate count](../thirds0103/status.md#counting-the-remaining-assignments), the assignments with this parity of 256 are precisely `333D` and `555D`. Use the retained rows in [these two assignments](../all1111/README.md) and the [support bound for unlisted labels](../tail355/README.md). Write the transformed large parity as $2q$. Take 28 at even $q$, 40 at $q=s\bmod4$, and 60 and 100 at $q=h,p\bmod2$ respectively. Here $s,h,p$ are bits.

Use [the fourteen keys](../join210/README.md#omission-in-one-region). For `101` and `111` append 0 or 1 for 270 in the corresponding large region, or 3 for either small region. When 270 is in region 0 append Y for 198 in region 1, N otherwise. All other triples take the suffix 2 and allow all destinations. Use [the three alternatives for 112](../extend355/README.md#proof-of-the-comparison) and both parities for 352 and 448.

| Keys in each assignment | Excluded alternatives at 112 | Cells |
|---|---|---:|
| `0002`, `0012`, `1010N`, `1013`, `1110N`, `1113` | All | 72 |
| `0102`, `0112` | S | 8 |
| `1002`, `1010Y`, `1011`, `1102`, `1110Y` | F and S | 40 |
| `1111` | All by [333D](../all1111/README.md) and [555D](../all1111/twin.md) | 12 |

For the first three rows use the ordinary mixed charge of 70 in full. Apply [the discount outside its digit](../full331/README.md#an-additional-discount-off-the-common-digit) and, when pricing E individually, [the length of 112](../t355/aligned/README.md#additional-compulsory-length). Individual E or F comparisons occur only with $s=1$. Both large regions have all 81 rows, allowing [the 44-unit saving](../t355/joint.md#recovering-the-overlap-at-5) on `1110`. The [verifier](confirm.py) checks the first 120 cells once each, including both parities of each of 352 and 448. For the last row use the separate argument with the address of 180.

S includes absence of 112. Its exclusion proves necessity, as deletion of a redundant class would preserve all hypotheses. With $s=1$ the remaining case E puts 112 in the half of 28. Agreement modulo 7 would make the class of 112 a subset of 28. With $s=0$ the two excluded keys starting in `00` force $h=1$. For $s=p=1$ the sole remaining keys are `1010Y`, `1011` and `1110Y`. In the first and last, absence of 198 could be charged to N. Deleting a redundant 198 would give that same excluded case.

## Further private points

For $s=1$, if 336 is absent or disagrees with 28 modulo 4 then 112 has private points in both large regions by [the exchange at 336](../force112/README.md#exchanging-112-and-336). For $s=0$ the same conclusion holds if 336 is absent or even, since putting 112 over an even 336 would violate its forced parity.

In `1010Y` and `1110Y` the digit of 198 modulo 11 differs from those of 22 and 66 since both classes contain its progression at the primes 2 and 3. If 396 is absent or outside $R_1$, the private points of 198 occupy both its lifts modulo 396. Otherwise place 396 on the lift containing them all, and move 198 over the former 396 or remove 198 if 396 was absent. The changed cover still has 270 in $R_0$ and now violates the necessary position of 198. Here 397 is prime, and the changed labels preserve the frame and the six coordinates.

## Verification

The transcripts for [333D](333D/replay.txt) and [555D](555D/replay.txt) use 35 and 34 vectors and give 2,790 and 2,774 tests, including 1,117 and 1,031 double events. The minimum normalized margins multiplied by $10^{15}$ and rounded down are 10,427,623,157 and 14,014,400,856 respectively. The width checks compare 1,139 and 1,095 sets of coefficients to an expansion over rows and binary addresses.

Use [the two external inputs](../choice389/README.md#replay) and run here. Append `--fast --paired` for the optional accelerators.

~~~sh
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 333D
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 555D
~~~
