# A private point of 270 when the common digit is F

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and external estimates](../finish1100/README.md#conditional-theorem). Work in word `0100100`, [geometry `555T`](../loss0100/README.md#geometry) and [orientation `111`](../even210/README.md#physical-lengths). Write $R_0,R_1$ for the original progressions of 30 and 42 modulo 6 respectively. Assume 150 lies in $R_0$, 210 lies in $R_1$, and both 70 and 210 agree with 150 modulo 5. Call their common digit $F$.

**Then 270 occurs in $R_0$ or $R_1$ and has a private point.** There is no condition on the witness sets or on the positions of 112, 198, 240, 250, 280, 330, 336, 352, 378, 396, 420, 462 or 600.

## Eight cases

Suppose 270 is absent or outside both large regions. Use [case X](../grouped40V/README.md#cases) for its transformed address. A class at 270 supported in the progression covered by 6 may be discarded, so an absent or inactive 270 can be given a nominal small address. As usual normalize the third of [126 in region 1](../force126T/README.md#conditional-theorem) to zero. The [first witness in quarter 1](../locate270T/quarter.md) forces 100 and 150 onto distinct lifts of $F$ modulo 25. The [simultaneous private points](../liftR1/README.md#conditional-theorem) at 70 and 210 force distinct columns at 7.

Use the following positions in [transformed coordinates](../routes389/README.md#proof). For 250 and 112, large means transformed even parity and small means transformed odd parity. For a specified eighth $i$ of 112 impose residue $2i$ modulo 16. Put absent classes among the small destinations where relevant.

| Tag | Quarter of 88 | 250 | 112 |
|---|---:|---|---|
| `199` | 1 | free | free |
| `039` | 0 | small | free |
| `339` | 3 | small | free |
| `009` | 0 | large | free |
| `300` | 3 | large | large, eighth 0 |
| `301` | 3 | large | large, eighth 1 |
| `303` | 3 | large | large, eighth 3 |
| `309` | 3 | large | small |

Exchange quarters 0 and 2 as needed for 88. When 88 is in quarter 3, this permutation still allows any even eighth of 112 to be moved to quarter 0. Within any quarter its two eighths can be interchanged. These permutations transport all finer positions simultaneously and preserve the other prescribed supports.

## Comparison

For a large region $z$, binary eighth $t$ and ternary ninth $j$, let $P$ indicate a prescribed large 250 and let $I$ indicate a prescribed large 112 with eighth $t$. Use the individual lengths

```math
\begin{aligned}
1000a &= 200+240[z=0]+40[t\text{ odd}]+200[t\bmod4=1]\\[2pt]
&\qquad+200[z=0][t\text{ odd}]+8P,\\[2pt]
7b &=[t\text{ even}]+z(1+[3\mid j])+I,\qquad
11c=1+z+[t\bmod4=q],
\end{aligned}
```

where $q$ is the quarter of 88. Retain the single mark 70 throughout region 0 and the pair 70 and 210 throughout region 1. Thus $7b+1+z\le6$. For caps $\delta_p$ write $\gamma_p=1/(1-\delta_p)$. The verifier checks $2\gamma_7/7\le1$ in all tests of region 1.

Use [the lift comparison](../ninthFV/README.md#lift-restrictions-on-a-whole-test) with

```math
r=([z=0]+[t\text{ odd}])[\delta_5\le a].
```

The verifier checks constancy of $r$ on every test. Although the compulsory length $a$ can vary, whenever $r>0$ the cap is at most that length everywhere in the test. The complete lists then need no suppression. Use the ordinary price in region 0 and the grouped price in region 1 with weight $1-r/4$. For the remaining weight $r/4$ use the ordinary price with the marked labels at exponent two on 5. These are comparison exponents only. In region 1 put both marked labels first in both orders. Round each endpoint upwards, then round the weighted average upwards. There is no shortening in the ternary coordinate. Retain the [weighted test in region 3](../fifth180V/weighted3.md).

For the [high and pure factors](../halves02/README.md#one-pair-and-additional-marks), use the ordinary event width when $r=0$ and $w=(5-r)\gamma_5/25$ otherwise. This gives the joint correction with the jump $H_7(b+(1+z)/7)-H_7(b)$. At $1000a=880$ or $888$, the selected mass is at most $\gamma_5(1-a)\le w$, so the enlarged event fills the selected measure. Use $U=1-H_5(a)=\gamma_5/5$ as its width in the correction and multiply the resulting pure coefficient by $5(1-a)$. No intersection credit is taken.

The eight positive comparisons exclude the presumed location or absence of 270. A redundant 270 could be deleted without changing the hypotheses, which proves privacy.

## Verification

The [verifier](check.py) uses eight integer lists with 1,092 tests in total. The minimum normalized floors, both at `300`, are 3399627170 in [fast mode](fast.txt) and 3399627171 in [signed mode](signed.txt), in units of $10^{-15}$.

The [physical audit](audit.py) checks [72 placements](audit.txt) before normalization, 251,776 projected residues and 24,480 physical cells with multiplicity. The [independent integration](review.py) checks [274,010 prices](review.txt) across 386 distinct requests. Of those prices, 271,855 agree exactly and 2,155 are higher by one unit due to rounding.

Use [the external inputs and evaluators](../grouped40V/README.md#verification) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
