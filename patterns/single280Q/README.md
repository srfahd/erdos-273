# The digit of 280 at the three remaining placements

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates giving the three distinct thirds](../right3DFQ/README.md#conditional-theorem). Thus the tag is `3CL02021`. Write $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively and $H$ for the half of 28. Use [the normalized coordinates](../cross3C/README.md#coordinates-and-orbits), with 112 on eighth 0 and 352 on sixteenth 3. Suppose 180 has the digit of 40 modulo 5 and 400 and 240 lie on eighths 1 and 7 respectively.

**None of the following placements is possible.**

| Position of 420 | Eighth of 336 |
|---|---|
| $R_0\cap H$ | 2 or 4 |
| $R_1\cap H$ | 4 |

There is no assumption on the digits of 240 and 420 modulo 5.

## Three alternatives for the digit of 280

Use the [suffix](../cross3C/README.md#coordinates-and-orbits) `pi317Kw` where $p=0,2$ specifies the quarter of 280 within $H$, $i$ is the eighth of 336 and $w$ puts 420 in $R_w\cap H$. Append another letter for 280. By [distinctness at 5](../locate270T/quarter.md), the following alternatives exhaust all five digits.

* D uses the digit of 40, 30 or 10.
* F uses the common digit of 100 and 150.
* S uses the common digit of 60, 70 and 210.

Use [comparison K](../cross3C/README.md#physical-comparisons) with the stated positions. Here 420 has price address $x\equiv0\pmod{12}$ for $w=0$ and $x\equiv4\pmod{12}$ for $w=1$. Keep its event at 7 on the corresponding half in the high and pure terms. Include the price of 280 at $x\equiv2p\pmod8$. Use the additional mark of 280 in high and pure terms only in $R_1$ for D and F. In particular S never depends on a second width for 280 at the common digit. Keep the nominal 888 thousandths on eighth 7 of $R_0$ and the ordinary clipping there. The [clipping lemma](../roofFV/README.md#clipping-lemma) allows repeated digits in the compulsory prefix, so 240 needs no prescribed digit. As in K, the three ninths of 180 may be represented by $j=0,3,6$ in $R_0$. Every new mark in that region is constant across the ninths or follows membership in this very third, so changing the third permutes whole rows.

## Shorter comparison intervals in the progression of 30

Work on a physical cell in $R_0$ on quarter $p$. Let $d,e$ be the caps at 5 and 7 in thousandths. Write $a$ for the compulsory individual length in thousandths at 5, equal to 648 where 180 is active and 448 elsewhere. Write $b$ for the compulsory count at 7, and $n=1-w$ for the presence of 420. Take this improvement only for $d\le a$. The actual individual length is at least $a$ in the same units, so [suppression](../six/events.md#suppression-order-and-events) leaves the ordinary comparison intervals of 70, 280 and any active 420 at their full width $v=200/(1000-d)$.

* In D, on the third of 180, the digit of 280 is entirely removed. Indeed 180 removes the digit of 40 there, and 30 and 10 remove their digits throughout $R_0$. Set $r=200$ there and $r=0$ elsewhere.
* In F, the class of 150 removes one lift modulo 25 throughout $R_0$. The other four lifts have total selected mass at most $4v/5$ by the cylinder bounds. Set $r=40$ throughout.
* In S take $r=0$.

Thus in the full physical list the interval for 280 may be shortened by $r/(1000-d)$. This uses the original event for 280. The enlarged events for the other marks still dominate the corresponding physical events. On the removed part the interval of 70 and that of 420 if present both extend to $v$. By [increasing differences of the pair loss](../rederive339/README.md#pair-loss), removing one target saves at least its marginal with no other inputs beyond the $b+1+n$ individuals at 7. The saving before compression is therefore at least

```math
\frac{r}{1000-d}\left(B_{b+n+2}-B_{b+n+1}\right),
\qquad B_j=\frac{(1000j-7e)_+}{7(1000-e)}.
```

Apply this deduction to the full physical list. In particular no condition about the presence of 150, 180 or 420 on a prefix is needed. The ordinary mixed prices are unchanged in $R_0$.

## Grouping in the progression of 42

For S take a test in $R_1$ lying wholly in quarter $p$, meaning binary depth $l\ge3$ and $u\equiv p\pmod4$. If $d>208$ and $7(1000-e)\ge3000$, [group the three targets](../group420/README.md#grouping-the-targets) 70, 210 and 280. They are compulsory throughout the test, have the same low type and use one digit at 5. The second inequality is exactly the required bound on their joint cost at 7. All other tests retain the previous pricing.

The verifier uses the existing group routine by interchanging the names 280 and 420 within this calculation and interchanging the prices back. Every positive strip has binary rank at least three and ternary rank at least one, so the two names have identical eligibility and low type there. Neither is present on a negative strip. This interchange changes no geometric address or physical mark. It works also when 420 is physically in $R_0$, since it only renames the optional slot in the price calculation.

Retain the [individual increments](../all296DV/README.md#increment-for-one-more-label) with 336 and 352 omitted. The increment for 280 is still valid. Its comparison interval contains the initial segment of width $W_1$ alongside 70 and 210, even in the grouped calculation. One can count its unit as the third target on this segment. Increasing differences then allow the other increments computed from the first two targets. This argument uses the untruncated mixed comparison and makes no demand on a separate event for 280 in S.

## Verification

The [verifier](check.py) uses [nine integer lists](weights.gz). Normalize the base, the physical savings and each individual increment separately by total regional weight, round each down in units of $10^{-15}$ and sum. There are 18 comparisons and 2,913 regional tests per mode. The least resulting floor is 917033851 at `3CL0202104317K0F` in both [fast](fast.txt) and [signed](signed.txt) modes.

The [audit](audit.py) checks [30 choices of placement and digit, 54 choices of third, 566,496 projected addresses and 32,490 physical cells](audit.txt), including the shortening and the individual increments. The [price review](review.py) checks [10,857 clipped prices and 11,374 triple prices](review.txt) by direct integration. In the latter calculation it uses 280 itself and applies the strip discount as a reduction of the rank-zero width.

Use [the external inputs and evaluators](../even420V/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~

## Closing the last position

By [the placement of 270 and 420](../right3DFQ/README.md), only `3CL02021` remains. The [first table for 420 with 30](../cross3C0/README.md) and [the one for 420 with 42](../cross3C/README.md) both force 180 to use the digit of 40. They leave exactly the three normalized placements in the theorem, which have just been excluded.

The [combined replay](replay.py) expands the two tables over both choices of quarter for 280 and all simultaneous sibling exchanges preserving eighth 0 of 112 and the normalization of 352. It checks the digits of 180 and 240 for each placement, dropping only the two containment cases at 240 described in [the physical comparisons](../cross3C/README.md#physical-comparisons). For each remaining placement it verifies that all five possible digits of 280 are covered by the final table. There are [81 comparisons and 13,002 regional tests](check.txt) per arithmetic mode across the three blocks. The full command also checks the twelve transcripts against fresh calculations.

~~~sh
python3 -B replay.py | diff -u check.txt -
python3 -B replay.py --full "$NOTE25" "$UPDATE" --parallel 4
~~~
