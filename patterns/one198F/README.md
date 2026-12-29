# Locating 198 when 40 agrees with 28 modulo 4

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In the original coordinates suppose that 40 and 28 agree modulo 4. Then **198 has a private point in the progression of 42 modulo 6**. Its digit modulo 11 differs from those of 22 and 66.

## Proof

Use [the position of 270](../small270F/README.md) with $R_0,R_1$ denoting the progressions of 30 and 42 modulo 6. The [nine tuples](../thirds0103/status.md#counting-the-remaining-assignments) each allow two halves for 100 and two regions for 270. Suppose 198 is absent or not in $R_1$. Append `N` to each of the four keys as in the [regional convention](../bothD/README.md#proof). This gives `0100N`, `0101N`, `0110N` and `0111N`. The fourth digit selects the region of 270. A missing 198 can be charged at a nominal address outside $R_1$.

Apply the [same comparison](../allT/README.md#reduction-and-comparisons) using the [physical length of 270](../digit210/README.md#the-physical-lengths) in its indicated region. The half of 28 uses even $q$ on the transformed large parity $x=2q$. The quarter of 40 is at $q\equiv0\bmod4$, and 60 has odd $q$. Thus even on the ninth of 270 the length sum at 5 does not exceed 888 thousandths. No excess saving is used. Retain the unrestricted large parity of 112 and both parities for 352 and 448. Restrict the weighted address of 198 as stated above and use no physical length from it.

All $9\cdot 4=36$ margins are positive, contradicting the nonpositive bound required of a cover. Removing a redundant class at 198 would preserve these hypotheses and yield another cover with 198 absent. Thus 198 has a private point. It cannot have the digit modulo 11 of either 22 or 66, since it would be contained in that class.

As in the [exchange with 396](../bothD/README.md#further-private-points), if 396 is absent or outside $R_1$, the private points of 198 must occupy both lifts modulo 396. Indeed, otherwise put 396 on the lift containing them and move 198 over the former 396, dropping 198 if 396 was absent. The two old classes were disjoint. This preserves the hypotheses and contradicts the proved location or necessity of 198.

## Reproduction

The [verifier](verify.py) uses 36 vectors. The [transcript](replay.txt) reports the tuple, key, regional test count, grouped event count and normalized margin scaled by $10^{15}$ and rounded down. The 1,830 tests include 683 grouped events. The minimum margin is **29,878,746,256**.

Run here with [the two external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the accelerators.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
