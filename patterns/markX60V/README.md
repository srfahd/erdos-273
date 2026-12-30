# Two further placements when 270 has no large contribution

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the hypotheses used for 112 and 240 in case X](../parity60V/README.md#conditional-theorem). In particular 250 is odd, 270 is absent, even or covered by 6, 10 and 30, and the residues at 70, 210 and 60 agree modulo 5. Let $H$ denote the half of 28.

**The class at 280 lies on $H$, and 462 is in the progression $R_1$ of 42 modulo 6. Both have private points.**

## Proof

Use [the comparison at 112 and 240](../parity60V/README.md#proof) with its conclusions. Thus 240 has even transformed address and 112 has transformed address 0 modulo 4. Keep both 330 and 378 in $R_1$. As before the ninth of 378 is $p=0$ or $1$.

Write $q$ for the quarter of 88 and $i$ for the eighth of 112. Exchange quarters 0 and 2 as necessary to put $q=0$ if $q$ is even, or to put 112 in quarter 0 if $q$ is odd. Swap sibling eighths within the chosen quarter of 112 as necessary. These binary permutations transport all finer placements, preserve $H$ and fix both odd quarters. The four possible pairs are

~~~text
(q,i) = (0,0), (0,2), (1,0), (3,0).
~~~

For 112 restrict the price to transformed residue $2i$ modulo 16. In both large regions add one to the prescribed individual count at 7 on eighth $i$. In region 1 the count would be five where all of 28, 42, 112, 126 and 378 are active. On those cells omit 378 from this individual count only. This is a conservative physical bound by monotonicity, with all mixed prices retained. Thus the count plus the two marks of 70 and 210 is at most six. All coefficients follow the [same mark calculation](../exterior60V/README.md#two-steps).

Use two separate tests for each triple $(q,p,i)$, with tags `qXLBpiP` and `qXLBpiR`.

* In P, restrict 280 to transformed residue 2 modulo 4. The [parity of 280](../small280V/README.md) already excludes a transformed odd address and absence. Leave 462 free.
* In R, restrict 462 to every transformed address except 4 modulo 6. This includes absence by a nominal small address. Leave 280 at its known even transformed parity.

No additional mark is used for either target. All sixteen margins are positive. Removing a redundant class at either target would preserve the hypotheses, proving the private-point claims.

## Verification

The [verifier](check.py) uses [eight integer lists](weights.gz) with 1,848 tests counted with multiplicity. For each $(q,i)$ and each violation the same list is used for both ninths, recomputing the physical coefficients. The minimum normalized floor is 9215956531 in units of $10^{-15}$ in [fast mode](fast.txt) and [signed mode](signed.txt), at `0XLB02R`. The [audit](audit.py) checks [both normalizations, 503,552 projected residues and 41,004 physical cells](audit.txt) with multiplicity. The [price check](review.py) performs [19,646 direct integrations on 38 clipped tests](review.txt).

Use [the external inputs and evaluators](../grouped40V/README.md#verification) in this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
