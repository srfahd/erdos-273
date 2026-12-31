# Locating 88 when 70 and 100 use the digit of 150

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses of the half theorem for 420](../halfFWF/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `101`, the class of 150 lies in the progression $R_0$ of 30 modulo 6 and 210 lies in the progression $R_1$ of 42. The first witness set $A$ is proper. Suppose 70, 100, 150 and 210 agree modulo 5, the [row FWF](../choices101W/README.md#six-surviving-triples).

**The class of 88 lies on the half of 100, in the quarter opposite 40 within that half.** With 40 on quarter 1 this is quarter 3.

## Proof

Use [the same placements and coordinates](../halfFWF/README.md#representatives), with $x=2t$ on the large parity. By the half theorem, 420 is on the half of 28. Write $q$ for the quarter of 88 and $s$ for the quarter omitted by $A$. Assume $q\ne3$. Up to interchanging the two even quarters the pairs $(q,s)$ are $(0,0),(1,0),(2,0),(0,3),(1,3)$. Set 126 in third 0 of region 1 and 270 in ninth 0 of region 0. For the ninth $h$ of 378 and third $y$ of 198 in region 1, use $(h,y)$ among $(0,0),(0,1),(1,0),(1,1),(1,2)$. Give 420 its own region $v=0,1$. Its transformed residue is $4v$ modulo 12. This gives 50 comparisons with tags $qhvys$.

Use [the physical counts and prices for FWF](../halfFWF/README.md#physical-counts-and-prices) with three changes.

* Use only the parity of 280 and the region of 336 in the mixed prices. Leave their finer positions free.
* Omit 336 from the compulsory count at 7. That count before marking is $[t\text{ even}]+z(1+[3\mid j]+[j=h])$ in region $z$ with $x\equiv z+3j\bmod27$.
* Use the extra mark at 7 exactly where 420 is active, namely $z=v$ with $t$ even. Leave 280 unmarked throughout.

Thus the first event still uses the two distinct lifts of 100 and 150 wherever both are present in the retained quarters of region 0. On the omitted quarter there is no deduction for either lift. The original 100 still gives an excluded lift in region 1 wherever active. All margins are positive, excluding every $q$ other than 3.

## Verification

The [verifier](check.py) uses [eleven new lists](weights.gz) indexed by $qhvs$ and otherwise reuses the [fifth digit lists](../spare100W/README.md#verification) indexed by $qh\mathrm{F}ys$. It recomputes all physical terms and address maxima in each comparison. There are 6,757 regional tests per arithmetic mode with multiplicity. The least margin at `21020` is 900,047,065 units of $10^{-15}$ in [fast](fast.txt) and 900,047,066 in [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 1,458 nominal placements, 1,573,600 projections and 105,300 physical cells with multiplicity. The [price review](review.txt) integrates the strips of 150 before averaging.

Use the same external files and compiled evaluators as in [the shared event calculation](../pair100W/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed --jobs 3 | diff -u review.txt -
~~~

Omit `--jobs 3` to check the prices in a single process.

## Joint count and remaining cases

The [independent enumeration](orbits.py) checks the two arithmetic transcripts of both [the half theorem](../halfFWF/README.md) and this theorem. It uses standard Python without the compiled pricing extensions. Fix 40 on quarter 1 and 270 on ninth 0 of region 0. Vary the quarter of 88, third of 126, ninth of 378, third of 198, the omitted quarter and the transformed addresses of 420, 280 and 336 modulo 12, 8 and 48 respectively. This gives $4\cdot3\cdot9\cdot3\cdot3\cdot4\cdot4\cdot8=124416$ nominal placements. Transport 280 and 336 by the same permutation used for 88 and the omitted quarter.

The [enumeration transcript](orbits.txt) assigns 62,208 placements to the 119 comparisons in the half theorem and 46,656 to the 50 here. The other 15,552 placements give 20 tags $qhvys$ up to these symmetries. Each has $q=3$, $v=0$ or 1, and $s=0$ or 3. The five pairs $(h,y)$ remain unrestricted by these two theorems. This is a count of the placements left by these verifiers, with no assertion of feasibility.

~~~sh
python3 -B orbits.py | diff -u orbits.txt -
~~~
