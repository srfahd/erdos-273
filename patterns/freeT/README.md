# Locating 198, 330 and 336 in 333T and 555T

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even. Use [the six destinations](../thirds0103/status.md#counting-the-remaining-assignments). In either `333T-1111-E` or `555T-1111-E` the following implications hold, with no additional condition on 60 modulo 5.

* **If 198 lies in region 1, then 330 lies there and has a private point.**
* **If 198 lies outside region 1 or is absent, then 336 lies in the even half of region 1 and has a private point.** The possibilities for 180 in this case are restricted further by the table below. Each row gives a necessary condition on one more label.

| Tuple | Possible positions of 180 when 198 is outside region 1 or absent | Additional necessary condition |
|---|---|---|
| `333T` | `000` | 448 on the large parity |
| `333T` | `110`, `111` | 352 on the large parity |
| `555T` | `110`, `111`, `300` | 448 on the large parity |

In particular, when none of the rows applies, **198 and 330 both lie in region 1 and have private points**. If 330 is absent or outside region 1, then 198 must have a private point outside region 1 and the table applies. These restrictions leave the addresses of 240 and 420 free.

## Proof

Write $x=2q$ on the transformed large parity. In [orientation 1111](../double1111/README.md) the class of 28 has even $q$, 40 has $q=1\bmod4$, 60 and 100 have odd $q$, and 270 lies in region 1. The letter `E` places 112 in the half of 28, [normalized to $q=0\bmod8$](../t355/aligned/README.md#address-of-112). Use [the positions of 180](../double1111/README.md#partition), writing `300` for either small region, independently of 198.

Apply [the simultaneous deletions](../extend355/README.md#proof-of-the-comparison). Remove 13 of the widest rows in the common region of 108, 162 and 486, twelve columns for 96 and 192 in the opposite small region, and one column in each small region for 256. The two large regions each retain 81 rows of width 128. In the following table the first factor is the number of rows.

| Tuple | Region 3 | Region 5 |
|---|---|---|
| `333T` | $14\times47$ and $27\times15$ | $54\times35$ |
| `555T` | $27\times35$ and $27\times3$ | $41\times47$ |

Use [the physical widths for 180 and 270](../double1111/README.md#widths-for-the-two-ternary-marks) when 180 is specified. In `010` the singleton sum at 5 on quarter 1 of the marked third is $1088/1000$, so include the ordinary excess above one. In `all` leave 180 unrestricted and omit its physical length. Keep the full mixed price of 70 in region 0, the [double event at 70 and 210](../join210/README.md#suppressing-two-targets-with-a-common-digit) in region 1 and [the support bound for unlisted labels](../tail355/README.md).

Use [one address per label](../m396/README.md#proof), summing across the tests before maximizing. For 198 and 330 this address has modulus 6. For 336 the modulus is 24. Its address $r$ belongs to the even half of region 1 exactly when $3(r\bmod 2)+(r\bmod 3)=1$ and $r\equiv0\bmod4$.

* In both `YN` comparisons place 198 in region 1 and 330 outside. Leave 180, 336, 352 and 448 unrestricted. The positive margins prove the first implication.
* In `N` and `N2` place 198 outside region 1 and leave 330 unrestricted. The two tags distinguish the weights. For `333T` the comparisons exclude `010`, `100`, `101` and `300`. For `555T` they exclude `000`, `010`, `100` and `101`.
* In `out` additionally suppose that 336 lies outside the even half of region 1. In `333T` test the three remaining positions of 180 separately. In `555T` use a single comparison with 180 unrestricted. All four margins are positive. This proves the second implication.
* In `448S` put 448 on the small parity and leave 336 free. This excludes `000` in `333T` and all positions in `555T`. To finish the middle row use [the comparison with 352 small](../odd333/README.md#a-comparison-in-333t-with-no-assumption-on-the-digit-of-60) for `110` and `111`.

A missing 198 may receive a nominal address either inside or outside region 1. In particular with 330 absent or outside, assigning 198 to region 1 would give the excluded `YN` case. Likewise a missing 330, 336, 352 or 448 can receive the corresponding excluded nominal address when the other hypotheses of that comparison hold. These nominal choices affect only nonnegative charges. Removing a redundant class at any of these moduli preserves the other placements used in that implication. This proves the private point assertions.

## Verification

The [verifier](confirm.py) checks six vectors in [16 comparisons](replay.txt), with 1,507 regional tests including 512 double events. It recomputes 493 distinct mixed price requests and checks 94 ordinary and 570 marked sets of widths. The smallest normalized margin multiplied by $10^{15}$ and rounded down is **1,952,157,402** in `333T-000` with 198 outside region 1 and 336 outside its even half. The separate comparison for 352 in the middle row uses [its own verifier](../odd333/free333.py).

Use [the two external inputs](../choice389/README.md#replay) and run from this directory. The optional flags `--fast --paired` enable the integer accelerators.

~~~sh
python3 -Bu confirm.py "$NOTE25" "$UPDATE"
python3 -Bu ../odd333/free333.py "$NOTE25" "$UPDATE"
~~~

## A private point at 112

Suppose 198 is absent or outside region 1. Then 112 has a private point in region 1 and differs from 42 modulo 7. To see this, 336 is necessary, lies in region 1 and agrees with 28 modulo 4. It must be disjoint from 112, since 112 divides 336. Otherwise 336 would be redundant.

If 112 has no private point in region 1, all its private points lie in region 0, as 6 covers the remaining odd progression. Put 336 on the part of 112 in region 0 and extend the old 336 to a class at 112. Every point of the old 112 in region 1 was covered by some unchanged class, since the old 336 was disjoint. The result still has 112 in E, so after binary normalization the preceding theorem applies. But the new 336 is in region 0, a contradiction. Agreement of 112 and 42 modulo 7 would cover the entire part of 112 in region 1, proving the last claim.
