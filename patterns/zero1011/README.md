# Locating 198 in orientation 1011

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. Use original residues. Suppose 40 and 100 differ from 28 modulo 4 and 60 agrees with 28 modulo 4. Write $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively.

**198 lies in $R_1$ and has a private point.** Its residue differs from the residues of both 22 and 66 modulo 11.

## Proof

By [the comparison on the small parity](../small1011/README.md), 198 has a private point and must occur in $R_0$ or $R_1$. The key is `1011` with 270 in $R_1$ and 112 in the half of 28. Suppose 198 is in $R_0$.

Use exactly the [same comparison](../small1011/verify.py) with new weights. In the transformed coordinate $x$ the progression $R_0$ is $x=0\bmod6$. Since $\gcd(198,24)=6$, every test compatible with this address contributes to the price of 198. Thus for the weighted totals $P_r$ defined in [the parity argument](../small1011/README.md#proof) replace the unrestricted maximum by $P_0$. All other prices are unchanged. In particular 352 and 448 are unrestricted and the full price of 70 is kept in region 0.

The nine strict inequalities below contradict the assumption. This leaves $R_1$. The two exclusions modulo 11 follow by [the private point argument](../small1011/README.md#proof).

## Verification

The [verifier](verify.py) checks [nine positive comparisons](replay.txt) with 751 tests, including 255 double events, and audits 119 sets of widths. The transcript gives the tuple, test count, double-event count and normalized margin multiplied by $10^{15}$ and rounded down. The minimum is **39,056,851,023** in `333T`.

Run from this directory with [the two external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the integer accelerators.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
