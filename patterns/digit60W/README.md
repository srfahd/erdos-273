# Two forbidden equalities with the digit of 60 in orientation 101

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates for the location of 270](../rightDistinctW/README.md#conditional-theorem). Thus the word is `0100100`, the geometry `555T` and the orientation `101`, with 150 in the progression $R_0$ of 30 modulo 6, 210 in the progression $R_1$ of 42 and distinct digits of 70 and 210 modulo 5. Write $a_m$ for the residue at modulus $m$.

**Both 70 and 270 differ from 60 modulo 5.** Moreover, if either 70 or 210 agrees with 40 modulo 5, then **88 agrees with 40 modulo 4 but differs modulo 8, and 270 differs from 150 modulo 5**.

## Placements

By [the previous comparison](../rightDistinctW/README.md), 270 lies in $R_0$. Use the same coordinates $x=2t$ on the large parity, with $H$ the half of 28 and 60, consisting of the even $t$. In $R_z$ write $x\equiv z+3j\bmod27$. Put 270 on ninth zero in $R_0$ and 126 on third zero in $R_1$ by independent permutations.

Use [the placement of 126](../union126/README.md), [250](../union250/README.md), [270, 280 and 420](../unionOdd/README.md), [198](../union198/README.md), [330, 378 and 396](../unionThree/README.md) and [the remaining simultaneous restrictions](../batchDistinctV/README.md). In this case of 270 with 30 we leave **600 unrestricted**.

Each tag starts with `L` followed by the quarter of 88 and the eighth of 112. If 88 occupies an even quarter put it on quarter 0, and put 112 on eighth 0 or 2 according as it is in the same or the other even quarter. Otherwise put 112 on eighth 0. These permutations carry all descendants with them and fix the odd quarters. The four prefixes are therefore `L00,L02,L10,L30`. The last letter specifies the assumption tested.

| Letter | Equality modulo 5 | Additional assumption |
|---|---|---|
| B | $a_{270}=a_{60}$ | None |
| N | $a_{70}=a_{60}$ | None |
| W | $a_{70}=a_{40}$ or $a_{210}=a_{40}$ | Only in `L30W` assume $a_{270}=a_{150}$ |

## Comparison

Use [the physical counts and the joint cap at 330 and 462](../rightDistinctW/README.md#proof) with the contribution of 270 moved to ninth zero of $R_0$ and no mark of 336. Use the same [weighted test in region 3](../fifth180V/weighted3.md). The following are the only changes.

* In B, 60 covers 270 on $H$. Delete the contribution of 270 on this half of its ninth, saving $s=200$ thousandths.
* In `L30W`, 270 covers 150 on that ninth. Delete the contribution of 150 there, saving $s=40$ thousandths.
* In both deletions take $s=0$ elsewhere. For each physical cell use the resulting compulsory length $a$ in thousandths at 5. The cap $d$ in the same units satisfies $d\le a$ in every test of $R_0$. As in [the ninth comparison](../leftDigitsV/README.md#the-ninth-of-270-in-region-0), the original singleton prices therefore admit credit $s/(1000-d)$ before compression. Indeed the physical loss at 5 with the original sum $a+s$ exceeds that with $a$ by this amount. The bound for each high or pure term uses the reduced count.
* In N, 60 covers 70 on $H$ in $R_0$. Omit the event of 70 there. In the mixed comparison [shorten the binary support](../halve70/README.md#the-exact-replacement) to the opposite half in whole-region tests. In a test contained in $H$, move 70 to the end of the price order and set its charge to zero. Keep it throughout a test on the opposite half. The price address of 70 retains its original parity in both regions.
* In W change the union in $R_1$ as follows.

Let $U$ be the compulsory upper mass and $r=\gamma_5/5$. On quarter 1 the class at 40 removes one entire digit of the union. Thus we may use the [one-digit comparison width](../cut40V/README.md#proof-of-the-first-assertion) $T=r$ there. Elsewhere use $T=\min(U,2r)$ as before. In every case $r\le T\le U$. Use this width in the [joint cap](../meetDistinctV/README.md#a-union-and-two-more-compulsory-classes), whose derivation requires only the stated bounds on $T$ and enlargement to $\min(m,T)$ on the selected mass $m$. In particular the event for 330 is still enlarged to $\min(m,r)$ with no disjointness assumption.

For the mixed calculation independently sort the two nonnegative coefficients $U-T$ and $T-r$ against their respective increasing supermodular losses. The same compressed label lists maximize each product. Both arrays are constant in the ternary direction here. Keep the ordinary positive ranks since every other positive depth at 5 has width at most $r$. No intersection deduction is used.

The twelve positive margins give the two exclusions and the stated implication. For the latter, the only surviving prefix is `L30`, where 88 occupies quarter 3 while 40 occupies quarter 1.

## Verification

The [verifier](check.py) uses [four integer lists](../support101W/weights.gz) and recomputes 1,632 regional tests in each mode. The least normalized floors in units of $10^{-15}$ occur at `L02W`, with 1314525202 in [fast mode](fast.txt) and 1314525204 in [signed mode](signed.txt). The [audit](audit.py) checks [the addresses, physical profiles and strip coefficients](audit.txt), including 377,664 projections and 29,592 cells with multiplicity. The [price review](review.py) checks [the support of 70 and the two sorted terms](review.txt) by direct integration. Use [the same external files and evaluators](../even420V/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
