# Locating 462 and 336 and forcing a private point of 112

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements used to locate the half of 280](../half280T/README.md#conditional-theorem). Thus the geometry is `555T`, orientation `111`, 150 is in the progression $R_0$ of 30, 210 and 270 are in the progression $R_1$ of 42 and the witness sets are `023` and `0123` respectively.

**The classes at 462 and 336 occur in $R_1$. Each of 462, 336 and 112 has a private point in $R_1$.**

## Proof

Use [the placement of 280](../half280T/README.md) to normalize its quarter to zero by the exchange of quarters 0 and 2. Now take **all four** quarters $r$ for 88 and all three choices $vh=00,10,11$ for the region and half of 420. The label of a comparison gives $r$, $vh$ and the modulus being tested. The twelve comparisons ending in `462` test 462 for absence or location outside $R_1$, using transformed residue different from 4 modulo 6. The twelve ending in `336` require 462 in $R_1$ and test 336 for absence or location outside $R_1$. In each test a missing class may receive a nominal even address.

Use [the physical lengths and the seven simultaneous pairs](../half280T/README.md#proof) with $s=0$. Preserve the same order of marks and the cut at $6-7b$ marks, always keeping 70 and 210 together in region 1. In the mixed prices use residue zero modulo 8 at 280 and the [earlier restrictions](../moreRightT/README.md) as before. Neither 462 nor 336 has any additional physical mark.

In `0-00-336`, `2-00-336`, `3-00-336` and `3-11-336` also use 198 in region 1. Write $d$ for its third. Add $z[j\bmod3=d]$ to $11c$ on ninth $j$ in region $z$. Its mixed price retains only the region restriction. For **each** representative $(i,p)$ of the ninths of 270 and 378 take all three values of $d$. A permutation normalizing the pair also transports the third of 198, so the resulting 21 triples cover all 243 possibilities. The audit checks this by direct transport. The bands at 5 are independent of these positions. For each test take separate maxima of high and pure coefficients and a minimum of the intersection saving over the whole list.

The 24 floors are strictly positive. To see the claim about private points, removing a redundant 462 of type 77 can only enlarge the grid to be covered in region 1. Removing 336 of type 7 can only decrease the number of available columns. Neither affects region 0. Thus the [same deletion argument](../right270T/README.md#proof) applies to both classes.

## A private point for 112 in the progression of 42

This removes the remaining exception in [the earlier statement at 112](../moreRightT/README.md#proof). Both 112 and 336 are odd and 336 lies in $R_1$. Suppose the class $C$ at 112 has no private point in $R_1$. Write $D$ for the class at 336. Use [the exchange at 112](../allT/exchange.md#an-exchange-when-336-is-required), checking the witness sets as follows.

Replace $D$ by $C\cap R_0$, a single class modulo $\operatorname{lcm}(112,6)=336$. Replace $C$ by the class modulo 112 containing $D$. This covers $D$ and the whole old trace of $C$ in $R_0$. Every point of $C$ in $R_1$ outside $D$ was covered by another unchanged class, and the third odd progression is covered by 6. Thus coverage and the frame are preserved.

Both labels have type 7 in [the two grid tests](../liftR1/README.md#two-tests-on-the-same-grid). On the same fine fibres the set of grid points to cover is unchanged. In $R_0$ the new 336 contributes the old column of 112 wherever it was active. The new 112 can only increase the number of available columns. Thus the new first witness set is contained in the old one. By [the three-quarter theorem](../closeCross/README.md) it still has at least three members, so it remains `023`. In $R_1$ the new 112 contributes exactly the old trace of 336, and the old 112 is removed. The number of available columns cannot increase, so all second witnesses persist.

We still have orientation `111`, 270 in $R_1$ and the same witness sets. Yet the new 336 lies in $R_0$, contradicting the placement just proved. Thus **112 has a private point in $R_1$**. Its digit at 7 differs from that of 42. If 112 agrees with 28 modulo 4, its digit at 7 also differs from that of 28.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 2,351 regional tests, including 496 grouped tests. The smallest floor in units of $10^{-15}$ occurs at `0-11-336` and is 559764342 in [fast](fast.txt) and 559764343 in [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 755,328 projected residues, physical and rank profiles, mixed support lengths, averaged requests and grouped prices.

Use [the external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
