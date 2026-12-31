# Two possible digits for 240 and for 180 in the progression of 30

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates for the location of 240](../loc240X/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. Suppose 270 has even residue. Write $H,K$ for the halves of 28 and 60 and $d_m=a_m\bmod 5$.

**The digit of 240 is either that of 40 or that of 60. On $K$ only the digit of 40 is possible. If 180 is in $R_0$, it too has one of these two digits. If in addition 240 is on $H$, 180 and 240 use different digits.**

## The three contrary hypotheses

By [the witness in the quarter of 40](../locate270T/quarter.md), the digits at 10, 30, 40 and 60 are distinct, and the fifth digit $F$ contains distinct lifts at 100 and 150 modulo 25. [240 lies in the progression of 30](../loc240X/README.md) with a private point. The [two alternatives for 180](../place180X/README.md) are A in region 5 and D in $R_0$ on $H$. It has a [private point](../supportX60V/README.md). In $R_0$ either class would be covered by 10 or 30 if it shared that digit. On $K$ the same applies to 60.

Keep the [normalization of the two thirds, 112 and 352](../loc240X/README.md#proof). Let $q,i,h$ be the quarter of 88, eighth of 112 and half of 396. Take all three pairs $(q,i)=(0,0),(0,2),(3,0)$ and both halves. Include 352 as a physical mark only when $(q,i,h)=(3,0,1)$, fixing its sixteenth as before. In D take the third of 180 to be 0 in $R_0$.

Use tags `qXLihdes` with $d$ equal to A or D and $e$ the eighth of 240. The final character $s$ specifies the hypothesis to exclude. For each of the six triples there are seventeen comparisons.

| Case | Hypothesis | Alternative | Eighth |
|---|---|---|---|
| P | $d_{180}=F$ | D | 9 denotes unrestricted |
| F | $d_{240}=F$ | A or D | 0, 2, 3, 4, 6, 7 |
| S | $d_{240}=d_{180}$ | D | 0, 2, 4, 6 |

The [same binary transport](../loc240X/transport.py) within quarter 3 preserves the set of six eighths. The projections of 240 now have transformed residues 0, 6 and 12 modulo 24, additionally restricted to $2e$ modulo 16 when specified.

## Overlap on the same physical cell

Use [the physical comparison](../loc240X/README.md#proof), now adding the 200 thousandths for 240 in $R_0$ on its specified eighth only. In P retain its ordinary price without marking its eighth. In D add 200 on the half and third of 180. Keep 250 throughout. In each physical cell take the following deletion $s'$ in thousandths.

* In P delete the 40 of 150 where 180 acts. Every such point of 150 already belongs to 180.
* In F delete the 40 of 150 where 240 acts. On $K$ delete also the 40 of 100 there.
* In S delete the 200 of 240 where both 180 and 240 act. On the common binary and ternary cell these two classes impose the same condition.

Every deletion preserves the physical union. No deletion meets quarter 1 of $R_0$, so the [clipped calculation](../small280V/README.md#clipping-on-quarter-1-of-region-0) is unchanged. For reduced length $a$ and cap $d$ at 5, in thousandths, recompute the high and pure bounds and the mixed bands with $a$. Retain the nominal price list. As in [the singleton deletion calculation](../no60DV/README.md#four-comparisons), the full-list credit before compression is

```math
\frac{(a+s'-d)_+-(a-d)_+}{1000-d}.
```

The affected lengths are 608, 648 and 808 thousandths. At 808 on $K$ use the ordinary bound with 70 omitted there. At 808 on $H$ we are in F at the intersection with 180. The [selected mass](../endD/README.md#when-180-and-270-meet) is at most $192/(1000-d)$. As $d<800$, the event for 70 can be enlarged to the whole selected space with capacity $200/(1000-d)$. For the high bound retain the coefficient at 800, zero at rank zero of 5. For the pure coefficient use the ordinary coefficient at 800 multiplied by $192/200$. This counts one extra target at 7 on the whole selected space. Neither argument requires the digit of 180 to be different from that of 70.

Keep [both marks and the intersection credit in region 1](../thirdX/README.md#counting-the-fifth-individual-condition-at-7). Add both regional credits with one downward rounding after weighting. All 102 margins are positive, proving the claims.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz). In fast mode use the [four binary strips](../spot240/four.py) because ranks three and four can have different bands. The signed mode computes the combined price before rounding. Minimum floors are in units of $10^{-15}$.

| Case | Comparisons | Tests | [Fast](fast.txt) | [Signed](signed.txt) |
|---|---:|---:|---:|---:|
| P | 6 | 831 | 55232894210 | 55232894211 |
| F | 72 | 9,621 | 34987649325 | 34987649326 |
| S | 24 | 3,292 | 88749935923 | 88749935923 |

The [audit](audit.py) checks [3,210,144 address projections and 242,244 cells](audit.txt) with multiplicity. The [price review](review.py) checks [26,367 prices on 51 distinct clipped tests](review.txt) by direct integration. After reproducing the [support table](../supportX60V/README.md#verification), use [the external inputs and evaluators](../grouped40V/README.md#verification) from this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
