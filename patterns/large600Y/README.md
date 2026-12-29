# Large parity at 400 and 600 with 750 in region 0

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In the original coordinates suppose that 40 and 100 differ from 28 modulo 4. In `333T-ESL` suppose 750 belongs to the progression of 30 modulo 6. **Both 400 and 600 have odd residues.**

By [the comparison of the 24 positions](../next180Y/transfer.md), the orientation is `1110Y` and only codes `001` and `110` remain. Both labels have private points by [the parity calculation](../parityY/README.md).

## Proof

Use [the joint comparison at 180 and 750](../next180Y/README.md) with 750 in region 0, and 336 in region 1 in the half of 28. Keep the two choices of charge address 4 and 16 modulo 24 at 336 and omit its physical length. The previous mixed discounts, high and pure bounds and the grouped event in region 1 are unchanged. In particular keep the ordinary credit of 96 thousandths on the ninth of 270 in quarter 1 of region 0. Take the smaller of the two additional weighted credits, 104 in quarter 1 or 80 in quarter 3 with the latter raised to a joint 88 in tests of the odd half or whole region.

In each code, test each label $m\in\lbrace 400,600\rbrace$ separately on the small parity. Its previous mixed charge was unrestricted. Write $d=\gcd(24,m)$, respectively 8 and 24. Sum the prices over tests compatible with each single transformed address $r\bmod d$ before maximizing. For the tested parity retain only **odd** transformed addresses, since these correspond to even original residues. All other terms are unchanged. In particular neither tested label contributes any compulsory physical length.

The [four margins](replay.txt) are positive. Each contradicts the required nonpositive margin for a cover in the tested case, proving the assertion.

## Reproduction

The [verifier](verify.py) uses 347 regional tests, including 132 grouped events. The output gives the code, tested label, number of tests, grouped events and normalized lower bound rounded down at scale $10^{15}$. The minimum is **13,742,501,813**. Run here with [the two external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the accelerators. Use `--cross` with these flags to check the modified mixed prices in Python.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
