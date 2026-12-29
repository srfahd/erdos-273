# Combining overlap and the mixed discount at rank one

This refinement is for triple `000` with $s=h$ in the [binary comparison](README.md). Work in region 0, where 270 occupies the marked ninth $j=0$. Let

~~~math
d=48+40[s=p],\qquad f=\frac{200-d}{8d},\qquad D_*=d-\frac{200-d}{8}.
~~~

Thus $0\le f\le1$. In thousandths the two possibilities for $D_*$ are **29** when $d=48$ and **74** when $d=88$.

## Reserving overlap

Write $A=P_s+P_{s+4}$ and $B=P_{s+2}+P_{s+6}$ as in [the overlap correction](README.md#the-overlap-correction). Use the same demand correction as there. Let $u$ be the amount in thousandths actually credited in a physical cell. We can arrange that $u\le(200-d)/8$ in **each unmarked row of the quarter of 40**, while retaining the entire stated correction.

* If the five larger classes repeat a digit, use only $u=200$ in the marked ninth of that quarter. Its mandatory length is $1000+d$, so this is allowed by truncation. No unmarked cell is charged.
* Otherwise let $a$ of the fine lengths fall on the digit of 40. Use $u=d$ in the marked ninth of the quarter of 40, $u=fa$ in each of the other eight ninths there and $u=d-a$ in the marked ninth of the other quarter of the same half. In the last two groups the mandatory length is $800+d$. The overlap bounds already proved at these cells permit all three amounts.

In the second case the two additional groups give, before trimming,

~~~math
8faA+(d-a)B=\frac{a}{d}(200-d)A+\left(1-\frac{a}{d}\right)dB
\ \ge\ \min\{(200-d)A,dB\}.
~~~

If $k$ rows modulo 243 were removed, each ninth still contains at least $9-k$ of its nine copies. Thus the original factor $(9-k)/9$ applies to all these lower bounds. Each chosen $u$ is at most the overlap and at most $(L-800)_+$.

## What remains on unmarked rows

Let $a_5$ be the sum of all singleton lengths at 5 in ordinary units. On an unmarked row of the quarter of 40 it is at least $(800+d)/1000$. After the chosen overlap credit use a measure of mass $\gamma_5(1-a_5+u/1000)_+$. The actual forbidden union has length at most $a_5-u/1000$, so this mass is feasible. Its loss is at most $\gamma_5(a_5-\delta_5)-\gamma_5 u/1000$. Its total mass is at most

~~~math
\gamma_5(200-d+u)/1000
\ \le\ \gamma_5(200-D_*)/1000.
~~~

This last bound lies between $\gamma_5/25$ and $\gamma_5/5$. In addition to removing rank zero, it permits the removal of $\gamma_5 D_*/1000$ from exact rank one. On marked rows use only the ordinary rank-zero rule with the stated overlap credit. The estimates for pure and high labels need no extra saving from rank one in this refinement.

## Compression

Use the [mixed rank-one comparison](README.md#mixed-costs) with its unchanged prefix and cap conditions. The extra discount is zero on the marked ninth and constant on the other eight ninths of the quarter of 40. Sort its binary weights increasingly in each row. This gives the same whole, half and quarter factors as before on unmarked rows.

Then sort the discounts increasingly in the ternary direction. There are at most nine surviving marked rows, all of which can be put among the 27 innermost rows. Discard the discount on all 27 of these rows. On each of the $54-k$ outer rows the unmarked value is still available. Consequently on **ternary rank one only** the extra discount for the mixed pair increment $C_1$ is $D_*/(1000-a_t)$ times the binary factor, with $a_t$ the cap at 5 in thousandths. Each physical unit of overlap and each unit removed from the rank-one mass has now been accounted for once.
