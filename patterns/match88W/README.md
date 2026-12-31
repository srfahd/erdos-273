# A single quarter for 88 in orientation 101

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates used to locate 270](../rightDistinctW/README.md#conditional-theorem). Thus the word is `0100100`, the geometry `555T` and the orientation `101`, with 150 in the progression $R_0$ of 30 modulo 6, 210 in the progression $R_1$ of 42 and distinct digits of 70 and 210 modulo 5.

**88 agrees with 40 modulo 4 and differs from it modulo 8.** In transformed coordinates this places 88 in quarter 3 when 40 is on quarter 1.

## Proof

By [the restriction on 70](../restrict70W/README.md), 88 cannot occupy quarter 1. Suppose 88 is on the half $H$ of 28. Then 70 and 270 agree modulo 5, and 100 and 150 agree modulo 5. We will need only the former agreement. By [the location result](../finish240W/README.md), 240 lies in $R_0$.

Use [the transformed coordinates and placements](../support101W/README.md#the-seven-comparisons). Normalize 88 to quarter 0, 40 to quarter 1, 270 to ninth 0 in $R_0$ and 126 to third 0 in $R_1$. The tests leave 600 unrestricted. No inequality from the [joint screen](../batch101W/README.md) is needed here.

Each tag is `iekbh`. The first three entries specify eighths of 112, 240 and 336, respectively. If $k=9$ keep 336 free on $H$ within $R_1$. For 352 use `x` for unrestricted, `o` for outside quarter 0, and a digit for its sixteenth within that quarter. The last entry specifies the half of 396 in $R_1$, with 0 for $H$, 1 for the other half and 9 for either.

| $i$ | $e$ | $k$ | $b$ | $h$ |
|---|---|---|---|---|
| 0 | 0, 1, 2, 4 | 9 | x | 9 |
| 2 | 1, 2, 6 | 9 | x | 9 |
| 2 | 0 | 0, 2, 4, 6 | x | 9 |
| 0 | 3 | 0, 4 | x | 9 |
| 0 | 3 | 2 | o, 0, 4 | 9 |
| 2 | 3 | 0, 2, 6 | o | 9 |
| 2 | 3 | 0 | 0, 4 | 0, 1 |
| 2 | 3 | 2, 6 | 4 | 0, 1 |

Exchange the two even quarters if necessary and then exchange sibling eighths to take $i=0$ or $2$. On odd quarters normalize 240 to eighth 1 or 3. On even quarters normalize it to 0 or 2 unless its quarter contains 112. For $e=3$ we can also exchange the sibling eighths in the even quarter not containing 112. This permits $k=2$ in place of 6 when $i=0$, or $k=0$ in place of 4 when $i=2$. For $i=2$ and $k=2,6$ this last exchange is still free, so 352 in quarter 0 can use eighth 4. In all inside cases exchange sibling sixteenths to choose the first child. Each exchange transports descendants. This gives the table. The [orbit check](audit.py) also enumerates the original positions including those of 352 on the small parity.

## Prices

Use the T calculation of [the two digits of 70](../restrict70W/README.md#proof) everywhere, with no deletion at 100. In the progression $R_0$ add 200 thousandths to the individual length at 5 on eighth $e$. On a cell with transformed coordinates $x=2t$ and $x\equiv3j\bmod27$ this gives

```math
a=448+40[t\text{ odd}]+200[t\equiv1\bmod4]+200[t\text{ even}]
   +200[j=0]+200[t\equiv e\bmod8].
```

Every cap $d$ at 5 in thousandths satisfies $d\le448$. Keep all singleton prices and take the excess credit $(a-1000)_+/(1000-d)$ before compression. Indeed the full individual loss is at most one, so nominal loss $(a-d)/(1000-d)$ admits this reduction [even when the individual classes overlap](../roofFV/README.md#clipping-lemma). For high and pure terms it suffices to truncate $a$ at 800. The marked event for 70 is omitted on ninth 0, with compressed ternary height $8/27$. Use [four binary strips](../spot240/four.py) in the fast evaluation.

Mark 336 at 7 on its specified eighth in $R_1$ and 352 at 11 on its specified sixteenth in both regions, only when those positions are fixed. Keep their full prices. In the outside case exclude transformed residue 0 modulo 8 at 352. A specified half $h$ at 396 restricts its address to $4+6h$ modulo 12, without any physical mark. The [joint bound](../meetDistinctV/README.md#a-union-and-two-more-compulsory-classes) is unchanged in $R_1$. No extra intersection deduction is used. All 27 comparisons have positive margin. This excludes $H$ and proves the theorem.

## Verification

The [verifier](check.py) uses [22 integer lists](weights.gz) and recomputes 3,790 regional tests per mode. The least floors in units of $10^{-15}$ occur at `03209` with 989176463 in [fast mode](fast.txt) and 989176466 in [signed mode](signed.txt). The [audit](audit.py) checks [16,384 placements, 849,744 address projections, 69,264 physical cells and 1,056 endpoints](audit.txt). The [separate integration](split.py) inserts the exact ternary endpoint and checks [all affected mixed prices](split.txt).

Use [the external inputs and evaluators](../batchDistinctV/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B split.py "$NOTE25" "$UPDATE" --signed | diff -u split.txt -
~~~
