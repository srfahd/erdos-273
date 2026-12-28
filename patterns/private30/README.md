# All nine lifts of 30 modulo 270

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even, in geometry `333T` or `555T`.

**The private points of 30 occupy every lift of its class modulo 270. Hence 270 is present with a private point.**

Apply the [restriction argument](../private60/README.md#restricting-one-class) with $m=30$ and $d=9$. Keeping eight of the nine lifts restricts the ternary support to 72 rows. On the missing ninth use only the digit of 10 to exclude mass at 5 outside the common digit of 70 and 210. In particular 150, whose length still contributes to the sum at 5, need not exclude an entire digit. Forego all improvements from 270 in region 0 while still pricing it. The two possible row types in region 0 have multiplicities 9 and 72. Charge 30 on every test there with 45 of the 54 rank-one rows and all 27 inner rows. The [audit](audit.txt) tests every possible missing ninth on 164 distinct inputs from 182 tests in that region.

| Geometry | Tests | Minimum for eight ninths | Case |
|---|---:|---:|---|
| [333T](333T/replay.txt) | 1,289 | 109,960,400,514 | `1110Y` |
| [555T](555T/replay.txt) | 1,151 | 176,993,522,128 | `1110Y` |

The [lower bounds](../private60/README.md#consequences-and-limits) in units of $10^{-15}$ are all positive, so leaving out any lift is impossible. The full-price diagnostic gives a negative upper bound in every case with these weakened estimates.

If 270 were absent, insert a class at 270 on one of the nine lifts. This is possible since 271 is prime. All the private points of 30 on that lift disappear, contradicting the theorem with unchanged frame, 88 and geometry. If 270 were redundant, first remove it. In particular 270 cannot agree with 30 modulo 30.

## Reproduction

Use the [two external paths](../choice389/README.md#replay) and run in this directory. The [optional accelerators](../digit210/README.md#exact-checks) allow `--fast --paired` on the first two commands.

~~~sh
python3 -Bu ../private60/check.py "$NOTE25" "$UPDATE" 2 --30
python3 -Bu ../private60/check.py "$NOTE25" "$UPDATE" 2 --30 --555T
python3 -Bu ../private60/audit.py --30
~~~

The [remaining geometries](more/README.md) extend the private-point assertion and its consequences to all 35 grids.
