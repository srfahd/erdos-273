# A column at seven selected by the digit at five

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates used to locate 270](../rightDistinctW/README.md#conditional-theorem). The word is `0100100`, the geometry `555T` and the orientation `101`. The class of 150 lies in the progression $R_0$ of 30 modulo 6, that of 210 in the progression $R_1$ of 42, and 70 and 210 have distinct digits modulo 5.

**The digits of 280 and 150 modulo 5 differ.**

## Replacing two events on a quarter

Let $G,J$ denote the [distinct digits](../lift270W/README.md) at 5 of 150 and 270. By [the placement of 70 and 100](../end400W/README.md), 70 uses $J$ and 100 uses $G$. On the half $H$ of 28 in $R_0$ the classes of 10, 30 and 60 cover three distinct digits, precisely the complement of $G,J$ by [the digit restrictions](../avoid270W/README.md#the-common-digit-of-40-and-60).

By [the half of 280](../half280W/README.md), its quarter $Q$ is contained in $H$. Suppose 280 has digit $G$. In $R_0$ on $Q$ replace 70 and 280 together by one condition at 7. At digit $G$ use the residue at 7 of 280. At every other digit use that of 70. This gives exactly the same covered set when 10, 30 and 60 are retained. The residues at 7 of 70 and 280 may be equal or different.

This replacement is local to the comparison. Each fixed point of the coordinates at 2, 3 and 5 sees exactly one condition of relative size $1/7$. In the [ordered count](../rederive339/README.md#compression-and-one-hand-calculation) the bound at 7 after fixing the coordinate at 5 depends only on the number of such conditions and allows any residues, including coincident ones. Thus the new condition counts as one individual at 7 on the full interval at 5. Its contribution to the physical count is one additional unit of $b$. Its mixed profile in $R_0$ uses the slot of 280 with exponents $(3,0,0,1,0)$ in prime order $2,3,5,7,11$. The full-interval discount at 5 also applies to this profile. In $R_1$ leave both labels entirely unchanged. Their actual directions, including that of 280, are common to all tests.

## The two comparisons

As in [the half comparison](../half280W/README.md) take $x=2t$, with 88 on quarter 3, 112 on eighth 0 and 240 on eighth 3 of $R_0$. These normalizations leave $Q$ on quarter $q=0$ or $2$ in $t$, with the actual address of 280 satisfying $x\equiv 2q\bmod 8$. Keep 352 and 600 unrestricted. The tags `30` and `32` give the eighth of 240 and $q$. On the complement of $Q$ in $R_0$, retain 70 except on ninth 0, where it is covered by 270.

The new profile at 280 is present on all of $Q$ in $R_0$, including ninth 0, since 280 may cover a point of digit $G$ there. The remaining support of 70 in $R_0$ is a product of the complement of $Q$ with eight ninths of $R_0$. As in [the support interpolation](../third70X/README.md#interpolation-on-the-ternary-axis), take ternary exponents 1 and 2 for 70 with weights $5/6$ and $1/6$ after compression. Use the same order at both endpoints. Interpolate independently in the binary coordinate as follows.

* In a test containing the full large parity the remaining width is $3/8$, the mean of $1/2$ and $1/4$.
* In the half $H$ it is $1/8$.
* In a test disjoint from $Q$ use the entire test width.
* In a test contained in $Q$ put 70 last with zero price.

Use the [physical and intersection bounds](../narrow240W/README.md) with the mark of 70 removed exactly on the stated parts of $R_0$. The length at 5 exceeds 800 thousandths only on ninth 0, where 70 is absent, and never exceeds 888. There is no singleton credit. Both margins are positive.

## Verification

The [verifier](check.py) uses [two lists](weights.gz) with 295 regional tests per mode. The least margin in units of $10^{-15}$ occurs at `30`, with 25255910549 in [fast mode](fast.txt) and 25255910553 in [signed mode](signed.txt). The [audit](audit.py) checks [205,800 entries of the column substitution, 62,944 direction projections and 5,022 cells](audit.txt). The [direct integration](review.py) checks [the mixed prices](review.txt) using literal cut points and the extended interval at 5 for 280. Use [the same external files and evaluators](../batchDistinctV/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
