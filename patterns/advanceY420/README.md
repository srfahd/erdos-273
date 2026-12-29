# Five further locations in Y0

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0101100` and [geometry `555T`](../loss0100/README.md#geometry). Write $R_0,R_1$ for the original progressions modulo 6 containing 30 and 42, respectively. Suppose the digits of 420 and 70 modulo 5 differ.

**The classes at 378, 462 and 336 occur in $R_1$. Both 112 and 88 agree with 28 modulo 4.**

## Proof

Use [the exceptional half](../join420R1/README.md), [the location of 198](../product420/README.md) and [the locations of 330, 396 and 112](../locateY420/README.md). Thus 420 is in $R_1$ on the half of 28, the three classes at 198, 330 and 396 are in $R_1$, and 112 is on the large parity. Keep the same orientation and [physical coordinates](../unionR1L/README.md#locations).

First file `378` excludes 378 outside region 1, and independently file `462` excludes 462 outside that region. An absent class may be assigned a nominal address outside the region. Once both are in region 1, file `N112` excludes 112 on the half opposite 28. These three files make no assumption on 270.

Now use [the location of 270](../endYX420/README.md), which puts 270 in $R_0$ and leaves [case Y0](../limits420/README.md). File `N336` excludes 336 outside region 1. This file allows either half for 112 on the large parity. Finally with 336 in region 1 and 112 on the half of 28, file `N88` excludes 88 on the opposite half. The initial N in these local file names indicates a comparison over ninths of 378.

### Physical lengths and compression

Use the [product and union comparison](../product420/README.md#physical-lengths). In every file start from the lengths $a,b,c$ at 5, 7 and 11 given by

```math
\begin{aligned}
1000a &=208+240[z=0]+40[q\text{ odd}]+200[q\bmod4=1]+200z[q\text{ odd}],\\[1pt]
7b&=[q\text{ even}]+z(1+[3\mid j]),\qquad 11c=1+z .
\end{aligned}
```

In all three files starting with N, add $z[j=k]$ to $7b$ for 378. As 126 is on the first third of region 1 and there is no other condition within the thirds there, permute ninths in each third to reduce the ninth $k$ of 378 to one of 0, 1 or 2. Maximize the high and pure bounds separately over these choices. Retain the full regional addresses of 378 for the mixed comparison. In `N336` and `N88` also add $200[z=0][j=0]$ to $1000a$ for 270. Its ninth in region 0 can be set independently of region 1. Keep the discount at 5 capped as in [the Y0 trial](../limits420/README.md). There is no physical input from 88, 112, 198 or 396.

The union coefficients for 70 and 420 on tests confined to the half of 28 in region 1 stay the same since $1000a=208$ there. Keep the two successive high and pure corrections there and the ordinary single correction elsewhere. The [verifier](check.py) also computes the intersection credit including 330, which gives zero after minimizing over ninths in every test used here.

### Verification

The five files give 611 regional tests including 28 union tests. In units of $10^{-15}$ the normalized floors are

| File | Regional tests | [Fast](fast.txt) | [Signed](signed.txt) |
|---|---:|---:|---:|
| 378 | 125 | 2521337822 | 2521337825 |
| 462 | 114 | 24613167138 | 24613167141 |
| N112 | 110 | 179574093670 | 179574093674 |
| N336 | 141 | 1398584729 | 1398584732 |
| N88 | 121 | 1178019015 | 1178019019 |

Each floor is positive, contradicting the nonpositive comparison required of a cover in the excluded case. The [audit](audit.txt) enumerates 8,192 nominal choices of the regions of 378, 462, 270 and 336 and the transformed residues of 88 and 112 modulo 8 and 16. Of these, 192 pass the first three restrictions with 270 outside region 0 and are covered independently by the location of 270. Eight pass all five restrictions with 270 in region 0. The audit checks 1,050 address projections and reconstructs lengths and credits on 15,120 physical cells.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay), then run in this directory with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
