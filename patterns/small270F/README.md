# Locating 270 when 40 agrees with 28 modulo 4

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In the original coordinates suppose that 40 and 28 agree modulo 4. Then **270 has a private point and lies in the progression of 30 or of 42 modulo 6**. In particular its original residue is odd.

## Proof

By [the half and parity restrictions](../allT/README.md#conditional-theorem), 60 differs from 28 modulo 4 and 112 has an odd residue. In the [nine remaining tuples](../thirds0103/status.md#counting-the-remaining-assignments) this leaves the two keys `0102` and `0112` according to the half of 100. In both, 198 and 270 have unrestricted addresses.

Suppose 270 is absent or on the small parity. Use the same [physical lengths, sorted bounds and price rules](../allT/README.md#reduction-and-comparisons) and the [support bound for unlisted labels](../tail355/README.md). Replace just the fourth digit of each key by 3. As in the [key convention](../bothD/README.md#proof), this restricts 270 to the two small regions. Concretely, in the sum of weighted charges for 270 take the maximum over its odd transformed addresses modulo $\gcd(24,270)=6$. Neither key uses its physical length in a large region. If absent, it may be priced at such a nominal address. The address of 198 remains unrestricted.

For 112 maximize over the entire transformed large parity (`L`), leaving both halves available. For 352 and 448 test all four choices `LL`, `LS`, `SL` and `SS`, permitting nominal locations for absent classes. All $9\cdot 2\cdot 4=72$ margins are positive, contradicting the nonpositive bound required of a cover. Removing a redundant class at 270 would preserve the hypotheses and give the excluded case of absence. Thus 270 has a private point. It cannot lie in the progression of 6, which would contain it, so its original progression modulo 6 is one of the two claimed.

## Reproduction

The [verifier](verify.py) uses 18 vectors and 1,552 regional tests, including 543 grouped events. The [transcript](replay.txt) reports the tuple, key, regional test count, grouped event count and the four normalized margins in the order above. Each margin is scaled by $10^{15}$ and rounded down. The minimum is **179,946,351,741**.

Run here with [the two external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the accelerators.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
