# The parity of 400 after locating 280

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses used to locate 280](../half280Q/README.md#conditional-theorem). Thus the word is `0100100`, the geometry `555T` and the orientation `111`. Put 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. Let 70 and 210 agree with 60 modulo 5. Suppose the classes at 112, 240, 250 and 270 have odd residues, 270 has a private point, and 198, 330, 378 and 396 lie in $R_1$.

**The class at 400 has odd residue and a private point.**

## Proof

Suppose 400 is absent or has even residue. Use [the same 688 positions](../tripleDV/README.md#the-688-positions) `qdLiyueh` and [the comparison with 462 marked](../half280Q/README.md#proof). On the large parity write $x=2t$ in transformed coordinates. Put 280 on the half $H$ of 28, so its transformed address is 0 modulo 4. At 400 restrict the price maximum to odd transformed addresses, allowing absence by nonnegativity. Neither label has an individual mark. Keep 336 and 352 unrestricted.

The individual counts $b,c$ at 7 and 11 in $R_1$ satisfy $b,c\le5$. The compulsory length at 5 is at most 648 thousandths. Keep the two grouped targets 70 and 210, the mark of 330, the rectangle of 462, [both unions](../end0BCDV/README.md#where-the-excess-discount-goes) under their original conditions, and all credits and clipped prices in $R_0$.

Use [the three deductions at 11](../place396DV/README.md#three-charges-on-nested-binary-partitions) simultaneously with [the deduction at 7 for 1050](../gain112DV/README.md#increments-for-arbitrary-powers). More explicitly, on each physical cell in $R_1$ put $\gamma_p=(1-\delta_p)^{-1}$ for cap $\delta_p$ and

```math
v=\gamma_5/5,\qquad
B(j)=\gamma_7\big((b+j)/7-\delta_7\big)_+,\qquad
C(j)=\gamma_{11}\big((c+j)/11-\delta_{11}\big)_+.
```

The mixed intersection saving already counts the first increment at 11 from 330 on $[0,v]$, and two increments at 7 from 70 and 210 on $[0,W]$ with $W\ge v/5$. These intervals belong to the comparison before compression. Therefore on each active cell deduct the following increments.

| Labels | Low part | Extra deduction per label |
|---|---|---|
| 660, 880, 1320 | $5\cdot11$ | $vB(0)(C(2)-C(1))$ |
| 1050 | $5^2\cdot7$ | $(v/5)C(0)(B(3)-B(2))$ |

Indeed the full comparison intervals have lengths $v$ and $v/5$ for these two types, neither of which undergoes suppression. Convexity of the untruncated functions gives the displayed lower bounds in the presence of the other increments. The two axes contribute additively to this saving. In particular keep both increments of the pair at 7 even when $b=5$. The rule reducing the grouped multiplicity to $\min(2,6-b)$ applies only in the high and pure bounds.

For label $n$ and price address $r$ modulo $\gcd(144,n)$ the increment is zero if $r\not\equiv4\bmod\gcd(6,n)$. Otherwise sum it with each test weight divided by 864 over the sixteenths and ninths in that test satisfying

```math
t\equiv r/2\bmod\big(\gcd(n,16)/2\big).
```

This gives a half at 660, an eighth at 880, the entire progression at 1050 and a quarter at 1320. Subtract the accumulated deduction before maximizing the cumulative price over addresses. Include zero in each maximum to allow absence.

All margins are positive. Removing a redundant class at 400 would preserve the hypotheses, including privacy of 270. This proves the private point assertion.

## Verification

The [verifier](check.py) uses [nineteen integer lists](weights.gz) with the same indexing rule as in [the placement of 280](../half280Q/README.md#verification). Use the four-character prefix with C replaced by B and F by D, followed by $h$. Replace the last character by H if $q=3$, $h=1$ and $y\ne e$. Use a separate list for `1DL01021`. Recompute the prices and physical counts in every position. Normalize the base, credit and four price improvements separately by total regional weight, round each down in units of $10^{-15}$ and sum.

There are 68,043 regional tests per mode. The least resulting floor at `1BL02011` is 34359184 in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.py) checks [21,652,736 addresses, 1,359,234 physical cells and 39,904 address charges](audit.txt) with multiplicity. It integrates 38,752 choices of subsets and physical parameters directly. The [price review](review.py) checks [439,967 union prices and 23,265 clipped prices](review.txt) by direct integration.

Use [the external inputs and evaluators](../even420V/README.md#verification) from this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
