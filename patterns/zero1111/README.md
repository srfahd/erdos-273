# The location of 198 when 40 and 100 are opposite 28

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. Use original residues. Suppose **40 and 100 both differ from 28 modulo 4**. Write $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively.

**198 lies in $R_1$ and has a private point.** Its residue differs from the residues of both 22 and 66 modulo 11. No further condition on 60, 198, 256 or 270 is required.

## Proof

The [orientation theorem](../allT/README.md#conditional-theorem) puts 270 in $R_0$ or $R_1$. If 270 is in $R_0$, the same result already puts 198 in $R_1$ with a private point. Suppose 270 is in $R_1$.

* If 60 agrees with 28 modulo 4, apply [the result for 1011](../zero1011/README.md).
* Otherwise the key is `1111`. The two D tuples are [excluded](../bothD/README.md#conditional-theorem). In each of the seven T tuples [the small-parity comparison](../small1111/README.md) already forces an odd 198 with a private point. Since 6 covers the remaining odd progression, it suffices to exclude 198 in $R_0$.

For this last exclusion use the [same comparison](../small1111/README.md#proof) with new weights. The only change in pricing is at 198. Its address now satisfies $x=0\bmod 6$ in the transformed grid. Thus retain only $P_0$ among [the weighted totals](../small1011/README.md#proof) for this modulus. All seven margins are strictly positive. In particular this argument needs no address of 180 or 336.

Finally, 22 is odd and 66 lies in $R_1$ by [the previous restrictions](../thirds0103/status.md#scope). Each modulus divides 198, so agreement with either modulo 11 would make 198 redundant.

## Consequences

The [exchange at 198](../allT/exchange.md#exchanging-a-class-with-two-larger-moduli) now holds under the hypotheses above, since changing 198, 396 and 990 preserves them. For example, if 396 is absent or outside $R_1$, the private points of 198 meet both odd residues modulo 4. If 396 and 990 are both absent then, in each of these two residues, they occupy at least two residues modulo 5. This gives at least four private residues modulo 1980.

In `333T-1111` and `555T-1111`, [the comparison at 330](../freeT/README.md#conditional-theorem) therefore forces 330 in $R_1$ with a private point.

## Verification

The [verifier](verify.py) invokes [the shared pricing code](../small1011/verify.py) with the key `1111` and sole address 0 at 198. The [seven comparisons](replay.txt) use 586 tests including 190 double events and check 134 distinct sets of widths. The transcript gives the tuple, test count, double-event count and normalized margin multiplied by $10^{15}$ and rounded down. The minimum is **43,593,050,141** in `333T`.

Run from this directory with [the two external inputs](../choice389/README.md#replay). The optional flags `--fast --paired` enable the integer accelerators.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
