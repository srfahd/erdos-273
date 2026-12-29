# Locating the half of 40

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In the original coordinates **40 agrees with 28 modulo 4**. Hence 40 and 60 lie in opposite halves modulo 4.

## Reduction

Suppose 40 differs from 28 modulo 4. Then [100 agrees with 28](../end1110Y/README.md#conditional-theorem), while [60 differs from 28](../end100F/README.md). Use [the locations of 198 and 270](../loc198F/README.md) to obtain the key `1100Y`. As in [the earlier comparison](../large1102/README.md), take the transformed large parity $x=2q$ with 28 and 100 on even $q$, 60 on odd $q$, 40 at $q=1\bmod4$, and 112 at $q=0\bmod8$. Use the progressions $R_0,R_1$ of 30 and 42 respectively.

Charge 270 in $R_0$, and charge 198, [330](../loc330F/README.md) and [378](../loc378F/README.md) in $R_1$. These four labels have transformed address 0 for 270 and 4 for the other three modulo 6. Distinguish the two parities of 352, allowing either if absent. Leave 448 unrestricted.

## Physical lengths

Take the ninth $Y$ of 270 at $y=0$ in $R_0$ and the third of 126 at $y=0\bmod3$ in $R_1$. In $R_1$ take the third of 198 at $y=t\bmod3$ and the ninth of 378 at $y=w\bmod9$. For $z=0,1$ use the following compulsory singleton sums at 5, 7 and 11 before subtracting any overlap.

$$
\begin{aligned}
1000a &=208+240[z=0]+40[q\text{ even}]+200[z=0,\ q\text{ odd}]\\
&\qquad+200[q\equiv1\bmod4]+200[z=y=0],\\
7b &=[q\text{ even}]+[q\equiv0\bmod8]+z(1+[y\equiv0\bmod3]+[y=w]),\\
11c &=1+z+[z=1,\ y\equiv t\bmod3].
\end{aligned}
$$

The extra lengths of 198 and 378 enter the [high and pure bounds](../full331/README.md#an-additional-discount-off-the-common-digit). At 5 the count of whole digits outside the common digit $G$ of 70 and 210 is at least $2-z+[q\equiv1\bmod4]$, from 10, 30 and 40. Try all 27 pairs $(t,w)$ and maximize each bound separately after [the ordered-row calculation](../extend355/README.md#proof-of-the-comparison). Identical multisets of marks on the nine rows give identical bounds. If only 80 rows remain, delete a copy of the least value before taking the relevant average. The mixed discount still uses only the lengths at 5.

Write $Q_i$ for the quarter $q\equiv i\bmod4$ in $R_0$. In $Q_1$ on $Y$ the nominal sum at 5 is 1048 thousandths. In all comparisons save the [ordinary 48](../large1102/README.md#physical-lengths) there. For `330T`, `333D`, `551T` and `555D` this direct comparison X suffices.

## Three alternatives for the other five tuples

Consider the whole digits of 10, 30, 40, 60 and the single child modulo 25 at 150. All are active on $Q_1$. Recall that [10, 30, 40 and 70 have distinct digits](../more40/README.md).

* H. If any two of the five restrictions overlap, save 40 thousandths on $Q_1$ outside $Y$. The nominal sum there is 848, so this is allowed by [truncation](../t355/joint.md#recovering-the-overlap-at-5).
* Otherwise the four whole digits are distinct, and 150 uses the fifth digit. Thus either 150 has digit $G$ (J) or 60 has digit $G$ (G).

For J and G consider the digit of 270. If it is one of the four whole digits, the overlap in $Q_1$ on $Y$ is at least 200 thousandths, giving 152 in addition to the 48 already used. Otherwise 270 covers the child at 150. This saves 40 in $Q_3$ on $Y$, where the nominal sum is 848. In both alternatives the remaining sums at the points of additional saving are at least 800. The choice of digit is common to all tests.

For a test in $R_0$ of weight $v$, cap $i/1000$ at 5 and $n$ retained rows, write

$$
c=\frac{v}{24\cdot81\cdot(1000-i)}.
$$

There are at least $n-72$ rows on $Y$ and $n-9$ outside it. Let $B_j$ sum $(n-72)c$ over tests containing $Q_j$. Add $\min(152B_1,40B_3)$ in J and G. In H add the sum of $40(n-9)c$ over tests containing $Q_1$.

For J use [the two endpoints at 5](../mark100/README.md#a-shorter-event-for-both-targets) in $R_0$ if

$$
i\le\min_{q\text{ in test}}\big(448+40[q\text{ even}]+200[q\text{ odd}]+200[q\equiv1\bmod4]\big).
$$

This lower bound on the nominal length before any saving ensures no spare capacity on the full physical list. Where a saving is used, the truncated construction still avoids the residue of 150. Thus the mass of $G$ is at most $4\gamma_5/25$. Take weight $1/4$ on the kernel charging 70 at depth two at 5 and $3/4$ on the ordinary kernel, rounding the mixture upward. In G, 60 suppresses 70 throughout the odd half of $R_0$. [Omit 70 there](../pairs550/README.md) and give it binary depth two in whole tests of that region. In all other tests retain the previous prices, including the shared event in $R_1$.

The [38 positive bounds](replay.txt) contradict the nonpositive bound required of a cover. This excludes all nine `1100Y` assignments.

## Verification

The [verifier](verify.py) uses 18 files, with 2,782 regional tests and 1,210 grouped events across the comparisons. The columns give tuple, key, restrictions on 112, 352 and 448, comparison, test count, grouped event count and normalized margin scaled by $10^{15}$ and rounded down. The minimum margin is **3,929,282,270**.

Run here with [the two external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the accelerators. Add `--cross` with these flags to verify the altered kernels directly.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
