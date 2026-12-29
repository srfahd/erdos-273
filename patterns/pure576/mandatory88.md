# Necessity of 88 on the first profile of 333D

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the same hypotheses as for the three destinations](next.md#conditional-theorem). Thus this is `333D-1010Y` with 432 on narrow rows of region 3 and 576 in region 5. All thirteen triples there are allowed.

**The class of 88 has a private point.** Its private points together represent at least **95** distinct residues modulo $N=62208$. This bound concerns the projection on the binary and ternary coordinates. It permits both residues 2 and 6 modulo 8, since 4 covers the multiples of 4 and 88 is on the original even parity.

## Mixed prices with a class deleted

Use the [same two grids and eight cases](next.md#repricing-the-three-classes). Start with a hypothetical cover satisfying the hypotheses, keeping all established locations, digits and external estimates. Delete the class of 88, if present. In the two small regions omit 88 before computing the [mixed prices](../rederive339/README.md#3-derivation-of-the-low-prices). Its original depth vector in the order $2,3,5,7,11$ is $(3,0,0,0,1)$. Skip the label at every rank. Recompute the other increments in the stored order, keeping the three caps of each test. In particular removing 88 may reduce the charge of a later label.

On the large parity use the previous comparison. An even class of 88 has no points there. Giving it the old nominal prices in the large regions is harmless since its allowed addresses lie on the small parity. Its final price is zero. There are no compulsory high or pure discounts requiring 88 in the small regions. In region 1 use [the high and pure refinement with 378 and 100](companions.md#the-second-comparison) from the original cover. Keep the unlisted estimate unchanged.

Use one vector for each of the four parity strings and each of the [two alternatives at 5](README.md#split-in-1010y). If deleting 88 left a cover, its margin would be nonpositive. All eight margins are strictly positive. This proves necessity and nonredundancy.

## A lower bound on private projections

All uncovered points after deletion project onto the set of residues modulo $N$ represented by private points of 88. For each such residue, the missing points also have the fixed first digit of 88 modulo 11. Thus in test $i$ the exceptional mass from a single projected residue is at most $\gamma_{11,i}/(11N)$. Indeed the binary and ternary coordinates start with restricted uniform measure. Conditional on the coordinate at 5, the [pair flow](../rederive339/README.md#pair-loss) bounds the marginal at 11 by $\gamma_{11,i}$ times uniform measure. The measure at 5 has mass at most one. Later primes preserve the earlier marginals. This is the [comparison with exceptions](../third420/README.md#a-comparison-with-exceptions) for an exceptional set restricted only at 2, 3 and 11.

Write $w_i$ for the test weights normalized to sum to one. Each projected residue appears in a single small region. For normalized margin rounded down to $d$ in units of $10^{-15}$ the projection size is therefore at least

```math
\left\lceil
 \frac{11Nd}
 {10^{15}\max_{z\in\{3,5\}}\sum_{i:\ z_i=z}w_i\gamma_{11,i}}
\right\rceil .
```

## Consequences

The [frame and placements](profiles.md#physical-enumeration) leave at most 32 ternary rows in region 3 before trimming. Indeed 108, 162 and 486 occupy 13 disjoint rows in total, and 432 uses nine entire narrow rows. The row of 486 cannot be among these last nine because 486 has a private point. In region 5 there are at most 54 rows. Thus a single residue modulo 256 accounts for at most 86 of the projected residues. **The private points of 88 occupy at least two residues modulo 256.**

Conversely each row accounts for at most 32 binary residues, since 88 fixes the address modulo 8. Therefore at least three residues modulo 243 are represented. If the residue of 88 is 2 modulo 8, the frame at 16 leaves only the columns 10 modulo 16. In this case each row contributes at most 16 residues and **at least six residues modulo 243** are represented.

## Verification

The [verifier](mandatory88.py) reads the [eight vectors](without88/) and gives the [replay](mandatory88.txt). The 732 tests include 351 double events. The smallest rounded margin is 36,863,758,562 in units of $10^{-15}$. The columns give the branch, parity string, test count, number of double events, rounded margin and lower bound on private projections. The optional fixed-size accelerator implements omission by giving 88 binary depth 16 beyond the last rank 15. With `--cross` the program checks every such request against the direct Python calculation with 88 removed from the eligible labels.

Use the [two external inputs](../choice389/README.md#replay) and run in this directory. The optional accelerator flags are `--fast --paired`.

~~~sh
python3 -Bu mandatory88.py "$NOTE25" "$UPDATE"
~~~
