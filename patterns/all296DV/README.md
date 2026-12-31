# Simultaneous deductions for 296 moduli

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses used to locate 280](../half280Q/README.md#conditional-theorem). Thus the word is `0100100`, the geometry `555T` and the orientation `111`, with 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42. Use [the normalization of 88 and 112](../tripleDV/README.md#the-688-positions). In this note take $q=0$ and $i=2$, so 88 and 112 occupy opposite quarters of the half $H$ of 28.

**The class at 336 must lie in $R_1$ on $H$ and have a private point.**

## The constant part of an intersection

Work on one physical cell in $R_1$ before compressing the binary and ternary coordinates. Use [the two-prime loss bound](../pair555T/product.md#local-bound) with [the two targets 70 and 210 and the mark of 330](../six/events.md#mixed-intersection-term). Let $a,b/7,c/11$ be the compulsory individual lengths on the axes 5, 7 and 11. We need $a\le4/5$, $b\le5$ and $c\le6$. For caps $\delta_p$ put $\gamma_p=(1-\delta_p)^{-1}$ and define

```math
\begin{aligned}
B(x)&=\gamma_7\big((b+x)/7-\delta_7\big)_+,&
C(x)&=\gamma_{11}\big((c+x)/11-\delta_{11}\big)_+,\\[2pt]
U&=\min(1,\gamma_5(1-a)),&
v&=\gamma_5/5,\\[2pt]
W&=\gamma_5\left(1/5-\min\left(4/25,(\delta_5-a)_+\right)\right).
\end{aligned}
```

Here $v/5\le W\le v\le U$. Use the untruncated functions $B,C$ in the mixed comparison. We give a justification that also covers extra labels **prime to 5**.

Let $P$ denote the list present independently of 5. On the initial comparison intervals at 5, write $P_s$ for this list together with the other labels whose intervals contain $s$. For either pair loss upper bound $Q$ or its improvement $Q^*$ in the cited proof, the comparison for the full list takes the form

```math
U Q(P)+\int_0^v\big(Q(P_s)-Q(P)\big)\,ds.
```

Indeed the [constant term](../loss0100/README.md#constant-term-at-rank-zero) is charged at the common upper bound $U$ on the selected mass, while all positive intervals have length at most $v$. Both pair bounds are nonnegative, increasing and supermodular in the inputs varying with 5, with the compulsory individual counts fixed. Thus this same expression is valid with $Q^*$ in place of $Q$. Subtracting gives the saving

```math
(U-v)D(P)+\int_0^v D(P_s)\,ds,\qquad D=Q-Q^*.
```

At additional individual lengths $x/7,y/11$, the difference is
$D=C(0)B(x)+B(0)C(y)-B(0)C(0)$.
Consequently a label prime to 5 is active on the whole comparison interval of length $U$. This argument uses no lower bound for the actual mass chosen on the 5-axis. The selected measure for the high and pure terms may still impose all the required deletions by [the joint event construction](../six/events.md).

## Increment for one more label

Use only the two targets on $[0,W]$ at 7 and the mark of 330 on $[0,v]$ at 11 in the starting counts. This already deducts

```math
C(0)\big(UB(0)+W(B(2)-B(0))\big)+B(0)v(C(1)-C(0)).
```

Consider an additional active label of low part $5^h p^k$ where $p$ is 7 or 11, $k\ge1$ and $h\ge0$. Use length $w=U$ if $h=0$. Otherwise use $w=\gamma_5/5^h$ except for exact type $5\cdot7$, where $w=W$ by [the suppression bound](../gain112DV/README.md#increments-for-arbitrary-powers). Write $r=p^{1-k}$ and $\Delta_r B(x)=B(x+r)-B(x)$, and similarly for $C$. The extra deduction is

```math
\begin{cases}
C(0)\big(t\Delta_r B(2)+(w-t)\Delta_r B(0)\big),
 &p=7,\quad t=\min(w,W),\\[2pt]
B(0)\big(t\Delta_r C(1)+(w-t)\Delta_r C(0)\big),
 &p=11,\quad t=\min(w,v).
\end{cases}
```

Each formula integrates the increment over the overlap with the original marks and the rest of the comparison interval. By convexity the increments only increase if we insert earlier extra labels first. Thus all the deductions are simultaneous. Each is subtracted at the physical position before compressing the original upper bound. The unmodified high and pure terms and [both unions](../end0BCDV/README.md#where-the-excess-discount-goes) remain valid.

Among the 517 mixed labels, omit the already counted
$22,28,42,66,70,88,112,126,198,210,330,378,396$.
Select all remaining labels divisible by exactly one of 7 and 11. This gives 193 multiples of 5 and 103 labels prime to 5, in 38 different low types. If an application adds individual marks, omit their labels as well.

## Summing at a consistent address

Write $R=2^{\nu_2(n)}3^{\nu_3(n)}$, $k=\gcd(R,864)$, $g=\gcd(R,144)$ for a selected label $n$. On physical residues $x\equiv4\bmod6$ modulo 864 sum the extra deduction times the test weight over all tests containing $x$. Call this $A_n(x)$ and use zero elsewhere. For each price address $y\bmod g$ deduct

```math
\frac{k}{864R}\min_{\substack{0\le i<k\\i\equiv y\bmod g}}
\sum_{\substack{0\le x<864\\x\equiv i\bmod k}} A_n(x).
```

Indeed the true address modulo $R$ determines a single lift $i$ for every test. Each compatible cell meets this address in density $1/\operatorname{lcm}(864,R)$ by the Chinese remainder theorem. Minimize over lifts only after adding the tests. Subtract this amount from each cumulative price before maximizing over the allowed addresses, including zero as an option for absence. The drop from the former maximum is an additional gain.

## Application to 336

Suppose 336 is absent or fails the proposed placement. Use [the preceding comparison](../half280Q/README.md#proof) with the price maximum at 280 now on $H$, transformed residue 0 modulo 4. At 336 allow all transformed residues other than 4 modulo 12. Do not mark either label individually. Keep all other domains, counts, marks, unions and credits. Apply the 296 gains. This also handles a missing 336 through the zero option. The 172 positions consist of the 112 cases with 270 in $R_1$ and the 60 cases with 270 in $R_0$ for this pair $(q,i)$. The positive margins exclude the assumption. Removing a redundant class at 336 would preserve the hypotheses, proving the private point assertion.

## Verification

The [verifier](check.py) uses [seven lists](weights.gz) on 30,341 regional tests per mode. Index the lists by the four-character prefix with C replaced by B and F by D, followed by $h$. Replace that last index by H when $h=1$ and $y\ne e$. Use one separate list at `0CL21011`. Recalculate all terms for each tag. Round each individual cell increment down at scale $10^{24}$ before summing it. Normalize the base, credit and each of the 296 gains separately by total regional weight, round each down in units of $10^{-15}$ and sum. Column `positive` counts the strictly positive rounded gains. The least resulting floors at `0CL22021` are 1627008277 in [fast mode](fast.txt) and 1627008278 in [signed mode](signed.txt).

The [audit](audit.py) checks [648 raw positions, 5,413,184 projected addresses and 369,018 physical cells](audit.txt) with multiplicity. A [separate calculation](intervals.py) integrates 44,118 individual increments by splitting at the endpoints and checks 2,956,508 address charges. The [price review](review.py) checks [199,562 union prices and 9,823 clipped prices](review.txt) by direct integration.

Use [the external inputs and evaluators](../even420V/README.md#verification) from this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
