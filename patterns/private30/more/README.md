# All nine subclasses of 30 on the remaining geometries

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../../README.md#attribution-and-review-status)

Under the [same assumptions](../README.md), every subclass of 30 modulo 270 contains a private point of 30. Use the [common calculation for 60 and 30](../../private60/more/README.md) with $m=30$ and $r=72$. In particular the shortened price uses at most 45 rows of ternary rank one, and up to three digits outside the digit of 70 are allowed on the omitted ninth. Neither 198 nor 270 has a prescribed destination.

The [replay](replay.txt) uses 16,970 tests in 264 certificates. After restoring the shortened price, the minimum normalized margin is 16037205464 in units of $10^{-15}$ in `1S-1112`. The [audit](audit.txt) covers 1,748 distinct sets of coefficients in region 0. All fourth-column bounds with the full price of 30 are negative. The [five further exclusions](../../private60/more/README.md#exclusions-with-the-full-class-of-60) come from the separate comparison with 60.

Use [the external inputs](../../choice389/README.md#replay) and run from this directory. The [optional accelerators](../../digit210/README.md#exact-checks) are selected by appending `--fast --paired` to the first command.

~~~sh
python3 -Bu ../../private60/check.py "$NOTE25" "$UPDATE" 2 --30 --more
python3 -Bu ../../private60/audit.py --30 --more
~~~
