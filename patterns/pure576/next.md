# Three simultaneous destinations in 333D

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even. Use **`333D-1010Y` with 432 in the narrow block of region 3 and 576 in region 5**. This is the [first profile](profiles.md#the-lower-profiles) of `333D`.

**768, 1152 and 1296 all occur with private points.** In that order their regions must form one of the following thirteen triples.

~~~text
053 055 153 155 353 355 513 515 533 535 551 553 555
~~~

In particular at least one of 768 and 1152 lies in region 5. Neither 1152 nor 1296 lies in region 0. If 1296 lies in region 1, both other classes lie in region 5. In ELS, 1152 must lie in region 5.

## Repricing the three classes

Use [the position of 112](../allT/README.md) to reduce to the four strings ELL, ELS, ESL and ESS at 112, 352 and 448. For each string apply the exhaustive [H1 and G270 split](README.md#split-in-1010y). Use the [simultaneous deletions](narrow.md#comparison) with the widths of the stated `333D` profile in place of the two `555D` profiles. These are 14 rows of width 48 and 18 of width 16 in region 3, and 27 rows of width 36 and 27 of width 32 in region 5.

Choose a new vector for each of the eight branches. Include the H1 gain only on H1. Use the shortened price of 70 only on G270. In the [verifier](next.py), $b$ is a lower bound for the normalized margin with all three full charges, multiplied by $S=10^{15}$ and rounded down. Let $W$ be the sum of regional test weights. For each of the three moduli $m$, write $C_m(r)$ for its weighted total pure charge over tests compatible with address $r$ modulo 24, including the physical multiplier in the two large regions. This address suffices because each modulus is divisible by 24. All three are divisible by 16, so use binary index 4. For 768 use the ternary average for a label not divisible by 9. For 1152 and 1296 use the other ternary bound.

For an address $r$ write $z(r)=3(r\bmod 2)+(r\bmod 3)$. Define

```math
D_m(z)=\frac{S}{W}\left(\max_r C_m(r)-\max_{r:\,z(r)=z} C_m(r)\right).
```

The unrestricted comparison charges the three maxima separately. Each restriction changes only that label's contribution. Consequently for a triple of regions $(i,j,k)$ we have the following lower bound on the same integer scale.

```math
b+\left\lfloor D_{768}(i)+D_{1152}(j)+D_{1296}(k)\right\rfloor .
```

For one absent label replace just its restricted maximum by zero and leave the other two unrestricted. Every such lower bound is positive. Deleting a redundant class at any of the three moduli preserves this profile, the split at 5 and the parity letters. Hence each class has a private point.

## Verification and limit

The [transcript](next.txt) gives the branch, string and base margin. Each of the next three lines lists the modulus followed by the four single-label bounds in regions 0, 1, 3 and 5, then the bound for absence. The line `remaining` lists the triples with nonpositive joint bound. The eight vectors are organized by branch, four in [H1](H1/) and four in [G270](G270/).

There are 1,018 regional tests, 379 double events and 139 width checks. Of the 512 combinations of branch, parity string and triple, 461 give a strictly positive bound. The smallest positive value is 904,913,947. The 51 nonpositive bounds project to the thirteen triples above. In particular `553` and `555` remain in every branch. These signs neither exhibit a cover nor rule out better weights.

Run here with [the two external inputs](../choice389/README.md#replay). Append `--fast --paired` for the optional accelerators.

~~~sh
python3 -Bu next.py "$NOTE25" "$UPDATE"
~~~
