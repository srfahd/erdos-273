# Locating 330, 378 and 396 in 1111

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. Suppose 40, 60 and 100 differ from 28 modulo 4 and 270 lies in the progression $R_1$ of 42 modulo 6. Use original residues throughout the statement.

**Each of 330, 378 and 396 lies in $R_1$ with a private point.** The conclusion for 330 [was previously known](../freeT/README.md#conditional-theorem) on two of the seven T tuples when 198 lies there. No further condition on 198, 180 or 336 is needed.

## Proof

The hypotheses give the key `1111`. The two D tuples are [excluded](../bothD/README.md#conditional-theorem). In the [seven T tuples](../allT/README.md#conditional-theorem), 112 must be in the half of 28. Use [the location of 198](../zero1111/README.md) to retain only $R_1$ at 198, as denoted by the suffix Y in the verifier.

Apply the [ordinary comparisons](../allT/README.md#reduction-and-comparisons) with 112 at octant zero in $x=2q$ on the transformed large parity. Keep the full price of 70 in region 0, the [double event](../join210/README.md#suppressing-two-targets-with-a-common-digit) when permitted in region 1 and the [support bound for unlisted labels](../tail355/README.md). Leave both 352 and 448 unrestricted. The extra restrictions below change only the weighted charges, keeping all physical lengths and widths of the ordinary comparisons.

For each tuple take the labels in order 330, 378, 396. For each label $m$ suppose it is outside $R_1$ or absent. In each comparison earlier labels in this order are already known to lie in $R_1$. For each of these labels and the current one, maximize the total weighted charge over compatible addresses $r$ modulo $\gcd(24,m)$ using the specified regions. The address moduli in order are 6, 6 and 12. The transformed region of an address is $3(r\bmod2)+(r\bmod3)$. Region 1 corresponds to $R_1$, and the other active regions are 0, 3 and 5.

Use one comparison for the three outside destinations together, except at 396 in `333T` and `555T` where we price each outside destination separately. An absent class or a class hitting no free point may be assigned a nominal outside destination. In every case the resulting margin is strictly positive, contradicting the necessary nonpositive bound. Deleting a redundant class would preserve all defining hypotheses. This proves each private-point assertion.

## Consequences

Both 330 and 396 differ from 22 and 66 modulo 11. The class of 396 also differs from 198 modulo 198. The class of 378 differs from 42 modulo 7 and, if it agrees with 126 modulo 9, it differs from 126 modulo 7. Indeed each prohibited agreement would make the class a subset of a smaller one. Here [22 is odd, 66 lies in region 1](../thirds0103/status.md#scope) and [126 lies in region 1](../force126/README.md).

## Verification

The [verifier](verify.py) checks [25 positive comparisons](replay.txt), with 2,198 tests and 677 double events. The [independent audit](../full331/audit.py) expands 364 sets of physical widths. Each output row gives the tuple, current label, allowed regions at that label, test count, double-event count and normalized margin multiplied by $10^{15}$ and rounded down. The minimum is **12,985,348,878** at 396 in region 3 of `333T`.

Run here with [the two external inputs](../choice389/README.md#replay). The optional flags `--fast --paired` enable the integer accelerators.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
