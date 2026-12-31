# Twenty-five compulsory labels in orientation 101 with distinct digits

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates used to locate 270](../rightDistinctW/README.md#conditional-theorem). Thus the word is `0100100`, geometry `555T`, orientation `101`, with 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. The digits of 70 and 210 modulo 5 are distinct. Write $H$ for the half of 28. In transformed coordinates use $x=2t$ on the large parity and $x\equiv z+3j\pmod{27}$ in $R_z$.

**Each of the 25 labels in the last part of the [support table](signed.txt) is necessary, has a private point and satisfies the indicated restriction.** The table gives a divisor and the permitted residues of $x$ modulo that divisor. In particular

* 432 and 576 have small parity, while 630 lies in $R_0$ or $R_1$.
* 180 lies in $R_0$, $R_1$ or region 5. In region 5 its residue is 23 or 35 modulo 36.
* 352, 400, 448 and 600 all occur. No parity is imposed on 600 in the comparisons.

Number the quarter $q$ of 88 and the eighth $i$ of 112 as below. The first part of the table gives the restrictions by placement on nine labels. Some useful consequences are as follows.

| $(q,i)$ | Further restrictions |
|---|---|
| $(0,0),(0,2),(1,0)$ | 400 has large parity. Neither 180 nor 240 lies in $R_1\cap H$. |
| $(0,0),(1,0)$ | 600 lies in $R_0$ or $R_1$. |
| $(1,0)$ | 180 lies outside $R_1$. If 420 lies in $R_0$, it lies on $H$. |

These are simultaneous necessary conditions. An entry retained in one column need not be feasible with an arbitrary choice in another.

## The seven comparisons

By [the location result](../rightDistinctW/README.md), 270 is in $R_0$. Use [its preceding placements](../batchDistinctV/README.md#conditional-theorem) and the [same physical comparison](../rightDistinctW/README.md#proof). The 600 assertion in the latter proof depended on placing 270 in $R_1$. Leave 600 unrestricted here. Put 126 on third 0 of $R_1$ and 270 on ninth 0 of $R_0$ by independent ternary permutations. Replace the indicator $[z=1][j=r]$ in the length at 5 by $[z=0][j=0]$. Keep 60 on $H$ in $R_0$, 40 on quarter 1 and 100 outside $H$. In particular no overlap correction from orientation `111` enters. Keep the union of the two digits at 5 of 70 and 210 in $R_1$ and the high and pure bounds with 330 and 462. There is no additional mixed intersection credit.

The letter L denotes 270 in $R_0$. The digits following L are $q,i,k$, the quarter of 88 and the eighths of 112 and 336. Use the same binary transports as for [270 in the other progression](../rightDistinctW/README.md#proof). First take `L009,L029,L109,L309`, with 9 leaving 336 free on $H$ in $R_1$. In the last case, for the absence test at 352 only, also take `L300,L302,L304`. These exhaust the choices at 336 by interchanging eighths 2 and 6 if needed. This last transport leaves the quarter of 88 and the eighth of 112 fixed. Its use to test absence avoids transporting any prescribed residue at 352.

## Recovering the supports

Apply [price recovery](../moreRightFV/README.md#recovering-placements) before rounding. Let $g$ be demand less all upper charges, $W$ the total weight of regional tests, and $f_m(r)$ the cumulative integer price at address $r$ modulo $d_m=\gcd(144,m)$, with scale $S=10^{16}$. Let $M_m$ be the maximum over the permitted addresses. For a label outside the 21 reserved in [the verifier](check.py), these four comparisons use no physical mark, grouping, special prefix or credit involving the label. With every other price retained at its maximum the selected address must satisfy

```math
\left\lfloor\frac{10^{15}}{W}\left(g+\frac{M_m-f_m(r)}{S}\right)\right\rfloor\le 0.
```

At absence set $f_m(-1)=0$, keeping the same order of the other terms. For instance 396 carries an address restriction from [the earlier theorem](../unionThree/README.md), but no physical mark. Its absence test omits the charge without requiring an actual address at 396. This subtracts the missing increment in the comparison by increasing differences. For a pure label it removes its individual charge. The [weighted region 3 test](../fifth180V/weighted3.md) and the six reservations are unchanged.

Among the 523 labels tested, 24 have strictly positive absence floors for all four placements. For 352, the absence floor in `L309` is negative. The three more specific comparisons above use the same list, mark 336 on its eighth and yield strictly positive absence floors for 352. Thus all 25 labels are necessary. A redundant label among them could be deleted without changing the physical hypotheses and the remaining classes would still cover. Hence each has a private point.

For the projected addresses use just the first four comparisons. Keep a permitted residue if its floor is nonpositive and if it is the image modulo $d_m$ of a point in the [free grid modulo 144](../gridDV/README.md#the-small-parity). The grid is needed before the row and column reservations. Its construction uses only the seven frame classes, independently of the orientation of 60. The binary and ternary normalizations here permute the two full large regions on that grid or act within them, leaving the small parity fixed. The last part of the table takes the union over the four normalized placements. For each resulting set report the least divisor of $d_m$ describing it.

## Verification

The [verifier](check.py) uses [four integer lists](weights.gz) and 940 regional tests per mode. Among the 25 positive lower bounds for absence, the minimum is 1802643282 in [fast mode](fast.txt) and 1802643284 in [signed mode](signed.txt), at 448. The [audit](audit.py) checks [220,304 addresses, 16,992 physical cells and 618 endpoint choices](audit.txt) together with the transports, strips, pair cap and agreement of the retained sets. The [separate review](review.py) checks [2,095 absence tests and the projected supports](review.txt) using integer numerators on the free grid.

Use [the external inputs and evaluators](../batchDistinctV/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
