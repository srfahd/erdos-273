# The digit of 210 opposite a common digit of 40 and 270

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the hypotheses of the quarter theorem](../quarterDistinctV/README.md#conditional-theorem). Thus we are in word `0100100`, geometry `555T`, orientation `111`, with 150 in the progression $R_0$ of 30, 210 in the progression $R_1$ of 42 and distinct digits of 70 and 210 modulo 5. Suppose 270 lies in $R_0$, shares the digit of 40 modulo 5, and 88 occupies quarter 3.

**Then 210 shares the digit of 30 modulo 5.**

## Proof

By [the location of 70](../cut40V/README.md#conditional-theorem), 70 uses the digit of 60 and 210 uses the digit of 30 or that of 150. Suppose 210 has the digit of 150. This is also the digit of 100 by [the first witness in quarter 1](../locate270T/quarter.md).

Use the [same positions as in the other two cases for 270](../leftDigitsV/README.md), with 88 in quarter 3 and 112 on eighth 0. Put 270 on ninth 0 in region 0 and 126 on third 0 in region 1. The first two digits of every tag specify the quarter of 88 and the eighth of 112. The third specifies the eighth of 336, with 9 indicating no restriction beyond its region and half. The final character specifies the sixteenth of 352, with `X` meaning outside quarter 3, including absence.

* In `309X` forbid transformed residues $6\bmod 8$ for 352.
* In `3003`, `3023` and `3043` transport 352 in quarter 3 to sixteenth 3. Add $1/11$ to its cells in both regions and require transformed residue $6\bmod16$ in the mixed comparison. Impose and count 336 in region 1 on eighth 0, 2 or 4 respectively.

These permutations preserve all other prescribed addresses. Exchange sibling eighths and sixteenths within quarter 3 to normalize 352. Eighths 2 and 6 for 336 are equivalent by a sibling swap in quarter 2. Carry all unspecified finer positions along with the permutations.

### Region 0

Each test lies in one half. Keep the [omission of 70 on the half of 60](../finishDistinctV/README.md#region-0) and the [selected mass comparison](../leftDigitsV/README.md) there. On the half of 28 keep the ordinary single mark of 70. One physical change is needed on quarter 1 of ninth 0. There 270 repeats the row of 40. Use the [duplicate comparison](../place240V/README.md#overlaps-on-the-ninth-of-270) to drop one copy, reducing the compulsory length at 5 in thousandths from 1088 to 888. With cap $d/1000$ all region 0 tests have $d\le448$, so the singleton credit there is $200/(1000-d)$. Each affected sixteenth in that ninth has measure $1/864$. Keep the nominal list in mixed prefixes, without the pooled overlap correction.

### Region 1

Use the [comparison with 330 and 462](../meetDistinctV/README.md#a-union-and-two-more-compulsory-classes) with one change. The comparison itself only needs those two labels in region 1, [as already proved](../batchDistinctV/README.md#conditional-theorem). Its use here is independent of where 270 lies.

Write $r=\gamma_5/5$, $U=1-H_5(a)$ for compulsory length $a$ at 5, and let $T$ bound the mass of the union of the digits of 70 and 210 at 5. On the half opposite to 28 take

$$
T=\min(U,9r/5).
$$

Indeed 100 excludes one lift of the digit of 210 throughout this half, so at most nine lifts modulo 25 remain for the union. Each has mass at most $\gamma_5/25$. Elsewhere take $T=\min(U,2r)$ as usual.

The proof of the comparison with 330 and 462 carries through because $r\le T\le U$, and the event may still be enlarged to mass $\min(m,T)$ for selected mass $m$. In particular the endpoint bound in $m$ uses exactly this enlarged mass. The pair cap at fixed indicators does not change. Use the new $T$ in both the pure and high coefficients and the [two mixed products of rank zero](../unionR1L/README.md#union-in-region-1). Sort the coefficients $T-r$ and $U-T$ separately. Their histograms are independent of the ternary row because 270 is in region 0. All four comparisons are positive after the stated credit.

## Verification

The [verifier](check.py) uses 603 regional tests. Both minimum normalized floors, in units of $10^{-15}$, occur in `3043`. They are 1565737395 in [fast mode](fast.txt) and 1565737398 in [signed mode](signed.txt). The [audit](audit.txt) covers 512 placements, 125,888 projected residues and 13,086 physical cells with multiplicity. On the 30 distinct region 1 profiles it includes 396 endpoint checks of the pair cap.

With [the same external inputs and evaluators](../batchDistinctV/README.md#verification), run in this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
~~~
