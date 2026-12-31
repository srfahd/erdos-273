# Five further intersection terms exclude even 270

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the twelve-pair frame](../trim88/README.md#conditional-theorem) and [Pérez's external estimates](../high389/README.md). Work in word `0100100`, geometry `555T` and orientation `111`, with 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42.

**The class at 270 cannot have even residue.**

Suppose it does. By [the location of 88](../end0DKX/README.md) and [the quarter of 400](../quarter400X/README.md), the remaining tags are `3XL017re`, with $r=2,4,6$ and $e=1,5$ the eighths of 336 and 400. We exclude all six using the [physical counts and restrictions of the eighth calculation](../mark400DKX/README.md#proof). Keep the same original upper prices, clipped prefixes, high and pure bounds and original mixed intersection credit. Add the following terms only in $R_1$.

## Additional saving before compression

Fix a physical binary and ternary cell in a test on $R_1$. Let the compulsory individual lengths on 5, 7 and 11 be $a,b/7,c/11$, respectively, so $a\le 488/1000$, $b\le5$ and $c\le6$. Write $\delta_p$ for the caps, $\gamma_p=(1-\delta_p)^{-1}$ and $h_p(y)=\gamma_p(y-\delta_p)_+$. Put

```math
\begin{gathered}
v=\gamma_5/5,\qquad
W=\gamma_5\left(\frac15-\min\left(\frac4{25},(\delta_5-a)_+\right)\right),\\[2pt]
B_0=h_7(b/7),\qquad C_0=h_{11}(c/11).
\end{gathered}
```

By the [mixed intersection argument](../six/events.md#mixed-intersection-term), at individual lengths $s,t$ on 7 and 11 we may deduct

```math
C_0 h_7(s)+B_0 h_{11}(t)-B_0 C_0
```

on the comparison intervals at 5. The proof uses the [increasing differences of the improved bound](../pair555T/product.md#local-bound) to compare the original and improved expressions on the initial intervals, before sorting in the binary and ternary coordinates. The original upper expression is then compressed and priced as usual. The [existing deduction](../thirdX/README.md#counting-the-fifth-individual-condition-at-7) already counts the two requirements at 7 from 70 and 210 on $[0,W]$ and one at 11 from 330 on $[0,v]$. Both intervals fit in the comparison length $1-H_5(a)$, where $H_5(a)=\min(1-v,h_5(a))$.

Consider only additional labels active on this physical cell. A label with low part $5^h7^j$ or $5^h11^j$ imposes an individual condition of length $7^{-j}$ or $11^{-j}$ on the corresponding axis during its initial interval at 5. The [suppression rule](../rederive339/README.md#singleton-loss-and-spare-capacity) shortens only the exact low type $5\cdot 7$. In particular the following interval lengths are available in the comparison.

* At 490 and 1470 the low part is $5\cdot 7^2$, hence the length is $v$. Use only the first $W$.
* At 630 the low part is $5\cdot 7$. Even after suppression the length is at least $W$ since the actual individual length at 5 is at least $a$.
* At 1050 the low part is $5^2\cdot 7$. The length is $v/5\le W$.
* At 660 the low part is $5\cdot 11$. Its length is $v$.

These are lengths of comparison intervals. For instance, imposing a smaller upper bound on the actual mass at a shared digit of 5 leaves the original upper length available for the nonsuppressed requirement. No equality of the actual digits of these five classes with those of 70, 210 or 330 is needed.

On $[0,W]$ the comparison already has $s\ge(b+2)/7$. When $(b+2)/7\ge\delta_7$, each additional length at 7 earns the full linear increment of $h_7$. On $[0,v]$ use $t\ge(c+1)/11$ for the same argument at 11. Thus set

```math
X=\frac{\gamma_7}{7}C_0\mathbf 1_{(b+2)/7\ge\delta_7},
\qquad
Y=\frac{\gamma_{11}}{11}B_0\mathbf 1_{(c+1)/11\ge\delta_{11}}.
```

The additional deductions per active label are

| Label | 490 | 630 | 660 | 1050 | 1470 |
|---|---:|---:|---:|---:|---:|
| Deduction | $WX/7$ | $WX$ | $vY$ | $vX/5$ | $WX/7$ |

All these increments add, including when several requirements are active together. Where the indicator vanishes use monotonicity and deduct zero. The functions $h_p$ are untruncated in the mixed comparison, even if an individual sum exceeds one. The [truncation to an effective multiplicity](../markRightFV/README.md#additional-marks-at-7-and-11) is retained in the high and pure terms.

## Correcting each price at its actual address

Use the [65-label table](../batchDKX/support.txt), which includes all five labels. For each of them consider an allowed transformed address $u$ modulo $\gcd(144,m)$. Give zero deduction if $u\not\equiv4\bmod\gcd(6,m)$. Otherwise use the following physical support in $R_1$.

* At 490, 1050 and 1470 use the whole progression.
* At 630 use the least deduction over the three thirds, summing over tests before taking the minimum.
* At 660 use the half of $u$ modulo 4.

Each test uses the intersection with its own binary prefix. Sum over binary sixteenths $i$ and ternary ninths $j$ of this support with weight $w/864$ per cell for a test of weight $w$, since a physical cell has mass $1/(6\cdot16\cdot9)$. For 660 the half condition is $2i\equiv u\bmod4$, and for 630 a third is specified by $j\bmod3$.

Write $D_m(u)$ for this accumulated deduction and $F_m(u)$ for the original cumulative price in mass units. In the gap calculation replace $\max_u F_m(u)$ by

```math
\max\left(\{0\}\cup\{F_m(u)-D_m(u):u\text{ allowed}\}\right).
```

Indeed every actual placement receives the deduction at its own address. The extra zero allows omission as well. This maximization is valid separately for each label since the cellwise increments are simultaneous.

## Verification

The [verifier](check.py) uses [two new lists](weights.gz). It generates six lists by transposing eighths 2 and 6 for $r=6$, and 1 and 5 for $e=5$, in the regional tests and the upper-bound weights indexed by eighths. Each list is checked afresh. Divide the original gap including the earlier credit and each of the five price improvements separately by total regional weight, round each down in units of $10^{-15}$ and sum. There are 1,042 regional tests per mode. At `3XL01741` and `3XL01745` the least sum is 9321553 in [fast mode](fast.txt) and 9321554 in [signed mode](signed.txt). Every sum is strictly positive, contradicting a covering.

The [audit](audit.py) checks [188,832 projected addresses, 16,308 physical cells and 1,152 interval calculations](audit.txt) over all subsets of the five labels at each distinct tuple of lengths and caps. The [price review](review.py) checks [9,306 prices in 18 distinct clipped tests](review.txt) by direct integration.

A [separate verifier](direct.py) sums over transformed residues $x\equiv4\bmod6$ modulo 864 and uses the individual addresses for 630. It restricts the interval of 1050 to $[0,W/5]$, also a valid lower bound. On the [7,992 cells](direct.txt) of $R_1$, with multiplicity, these choices give the same six signed rows including the five displayed floors in each.

Reproduce the [location of 88](../end0DKX/README.md#verification) and the [quarter of 400](../quarter400X/README.md#verification) first. Use the [external inputs and evaluators](../grouped40V/README.md#verification) from this directory.

```sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B direct.py "$NOTE25" "$UPDATE" --signed | diff -u direct.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
```

## Combined replay

The [replay](replay.py) checks the [last fourteen blocks](check.txt) after [the placement of 180 and 240](../third70X/README.md#combined-replay). The main comparison tables have 388 rows and 56,310 regional tests counting multiplicity in each mode. A private-point row using the same weighted sum for six labels is counted once. The last stage moves from 36 joint placements to fourteen, expands these to 112 by the eighth of 400 and reduces them to 48, 24, six and finally zero. The [screen on ten axes](../batchDKX/README.md#integer-inequalities) is checked separately from these placement counts.

Run the first command for the record checks alone. The second runs the individual verifiers, recomputes both screen tables and checks the auxiliary audits too. It uses NumPy and the same two directories of external inputs. GPU timings play no role.

~~~sh
python3 -B replay.py | diff -u check.txt -
python3 -B replay.py --full "$NOTE25" "$UPDATE" --parallel 4
~~~

Together with the [first](../outsideX/README.md#combined-replay), [second](../loc240X/README.md#combined-replay) and [third](../third70X/README.md#combined-replay) replays this gives 1,241 comparisons and 176,688 regional tests per mode after the [fourteen-label result](../supportX60V/README.md). These are counts of the supplied main tables. They include auxiliary results, and exclude further runs of the same rows for independent checks.
