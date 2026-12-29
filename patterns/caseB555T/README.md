# Locating 126 when 250 has odd residue

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0101100` and [geometry `555T`](../loss0100/README.md#geometry). Write $R_0,R_1$ for the original progressions modulo 6 containing 30 and 42 respectively. **If 250 has odd residue, then 126 occurs in $R_1$ and has a private point there.** In particular its residue differs from that of 42 modulo 7.

Use [the known locations](../unionR1L/README.md#locations) and [orientation 111](../side555T/README.md). Let $G$ denote the common digit of 70 and 210 modulo 5. Separate the cases `GT` and `NG` according as 100 uses $G$ or another digit. Refine them as follows. A missing label may be assigned a small destination.

| Suffix | Parity of 250 | Location of 126 |
|---|---|---|
| A | Even or absent | Free |
| B | Odd | Outside $R_1$ or absent |
| F | Odd | In $R_1$ |

We prove both B cases impossible. The A and F files record unsuccessful comparisons using the same rules.

## Joint width at 5 and 7

Use the [cap and length conventions](../unionR1L/README.md#physical-bounds) with $q$ the physical eighth, $j$ the ninth and $z=0,1$ the large region. For F put 126 on the first third of region 1. In all six tests leave 198 unrestricted. The compulsory lengths are

```math
\begin{aligned}
L=1000a &=200+240[z=0]+8[B\text{ or } F]+40[q\text{ odd}]\\[1pt]
&\qquad+200[q\bmod4=1]+200[z=1][q\text{ odd}],\\[1pt]
7b&=[q\text{ even}]+z+[F][z=1][3\mid j],\qquad 11c=1+z .
\end{aligned}
```

Set $U=1-H_5(a)$, $v=\gamma_5/5$, $n=1+z$ and $\Delta=H_7(b+n/7)-H_7(b)$. There are $n$ extra individual conditions of length $1/7$ on $G$, from 70 and in region 1 also from 210. The number of digits still available outside $G$ is at most

$$
d_*=2+[z=1][q\text{ even}]-[q\bmod4=1].
$$

Indeed remove 10, remove 30 in region 0 or 60 in its half in region 1, and remove 40 in its quarter. All these exclusions are outside $G$ by the [private points of 70](../trace70allL/README.md), [its two halves](../twins555T/README.md) and [separation from 40](../side555T/README.md). The active digits are pairwise distinct by [the two traces of 40](../both40/README.md) and the private points of 30 and 60.

In `NG` on $q\bmod4=3$, 100 removes a further child modulo 25 outside $G$. Its digit differs from 10, 30 and 60 by [the two traces of 100](../both555T/README.md#digit-consequences). Thus the mass off $G$ is bounded by

$$
M=\min(U, (d_*-[\mathrm{NG}][q\bmod4=3]/5)v).
$$

On the quarter of 40 we forgo this extra reduction in order to retain $M\ge v$. Use the [joint rank-zero correction](../side555T/README.md#files-and-physical-bounds) $(U-M)\Delta$ in the high and pure bounds, before including the factor at 11.

## Mixed prices in GT

Use the ordinary [ninth comparison](../ninth555T/README.md#compression-and-verification), including the singleton bound and the rank-zero saving at 5. At an odd $q$ in `GT` where $L\ge 1000\delta_5$, no spare capacity at 5 is needed. The singleton 100 deletes one of the five children of $G$. Each of the $n$ specified targets at 7 therefore has available mass at most $4v/5$ at 5, in place of $v$. The singleton at 100 already appears in $L$. Here we change only the upper mass of the targets.

In the initial interval comparison shorten these targets to $4v/5$. On the interval from $4v/5$ to $v$ the old loss included all $n$, while the new one includes none of them. The [pair loss](../rederive339/README.md#pair-loss) has increasing differences. Keeping just the compulsory individual conditions at 7 of total length $b$ and dropping every other optional input gives a lower bound $\Delta$ for the loss difference. The compulsory conditions are present throughout the interval since they are prime to 5. Thus we can subtract

$$
(v/5)\Delta
$$

from the ordinary mixed bound in this cell, before sorting. Keep the ordinary price calculation on all labels and apply this saving only to the full physical list. There is no mixed saving on the other cells. The high and pure correction bounds separate terms. The two small regions keep the ordinary comparisons.

## Verification

The [verifier](check.py) sums the mixed saving with cell mass $1/432$, weights it by the test multipliers and rounds this normalized credit and the base comparison down separately. A cover requires a nonpositive total. Here are the floors in units of $10^{-15}$.

| Case | Regional tests | With mixed credit | [Fast](fast.txt) | [Signed](signed.txt) |
|---|---:|---:|---:|---:|
| GT-B | 70 | 11 | 12048260550 | 12048260552 |
| NG-B | 106 | 0 | 1283303958 | 1283303959 |

Both cases are excluded. Deleting a redundant 126 would preserve the hypothesis on 250 and put us back in B. Agreement with 42 modulo 7 in $R_1$ would make 126 redundant. This proves the theorem. The four negative results for A and F in the transcripts give no existence conclusion.

The [audit](audit.txt) enumerates 720 normalized choices of the relevant digits, parity of 250 and regional and ternary choices for 126. It counts the available children modulo 25 directly and reconstructs the physical terms in 14,310 cells of the six comparisons.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay). In this directory run with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
