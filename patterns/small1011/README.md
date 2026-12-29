# The parity of 198 in orientation 1011

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. Use original residues. Suppose 40 and 100 differ from 28 modulo 4 and 60 agrees with 28 modulo 4. Write $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively.

**198 occurs in $R_0$ or $R_1$ and has a private point.** In particular its residue is odd and differs from 22 modulo 11. If 198 lies in $R_1$, it also differs from 66 modulo 11.

## Proof

By [the location of 270](../common180T/conclusion.md), the class at 270 lies in $R_1$. This gives the key `1011`. The [orientation theorem](../allT/README.md#conditional-theorem) puts 112 in the half of 28. We may therefore take the case E, with $q=0\bmod8$ at 112 in the transformed coordinate $x=2q$.

Apply the original [two D comparisons](../bothD/README.md#proof) and [seven T comparisons](../allT/README.md#reduction-and-comparisons) with new weights. Use the same domains and the same compulsory lengths, including [112](../t355/aligned/README.md#additional-compulsory-length). Keep the full price of 70 in region 0 and use the [double event](../join210/README.md#suppressing-two-targets-with-a-common-digit) when permitted in region 1. Include the [support bound for unlisted labels](../tail355/README.md). Leave both 352 and 448 unrestricted. These comparisons impose no further address constraints on 180, 240, 330, 336, 378, 396 or 420.

Suppose 198 has an even original residue. It lies on the small parity of the transformed grid. The only change in pricing is at 198, with address modulus $\gcd(198,24)=6$. For each $r$ modulo 6 let $P_r$ be the sum of all weighted charges of 198 in tests compatible with $x=r\bmod6$. Use $\max(P_3,P_5)$ in place of the unrestricted maximum. This allows both small regions. A class meeting no free point or an absent 198 may likewise receive this nonnegative charge nominally.

Every comparison gives a strictly positive margin, excluding those alternatives. A redundant 198 could be deleted without changing the frame, the six destinations, the key or the hypothesis at 112. Hence 198 has a private point. The class of 6 already covers the odd progression outside $R_0$ and $R_1$. Agreement of 198 with 22 modulo 11 would make it redundant since both are odd and $22\mid198$. The same argument applies to 66 in $R_1$ since $66\mid198$ and the two classes then already agree modulo 6.

## Verification

The [verifier](verify.py) checks [nine positive comparisons](replay.txt), one per tuple, using 701 tests and 280 double events. The [independent expansion](../full331/audit.py) checks 134 distinct sets of widths. The transcript lists the tuple, test count, double-event count and normalized margin multiplied by $10^{15}$ and rounded down. The minimum is **36,125,965,320** in `555D`.

Use [the two external inputs](../choice389/README.md#replay) and run from this directory. Optional flags `--fast --paired` enable the integer accelerators.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
