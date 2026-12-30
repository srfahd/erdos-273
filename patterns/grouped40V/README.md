# Locating 270 when 70 and 210 both use the digit of 40

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and external estimates](../finish1100/README.md#conditional-theorem). Work in word `0100100`, [geometry `555T`](../loss0100/README.md#geometry) and [orientation `111`](../even210/README.md#physical-lengths). Write $R_0,R_1$ for the original progressions of 30 and 42 modulo 6 respectively. Assume 150 lies in $R_0$, 210 lies in $R_1$, and the classes at 70 and 210 both agree with 40 modulo 5.

**Then 270 occurs in $R_0$ and has a private point.** There is no condition on the witness sets or on the positions of 112, 198, 240, 250, 280, 330, 336, 352, 378, 396, 420, 462 or 600.

## Cases

The [simultaneous private points](../liftR1/README.md#conditional-theorem) at 70 and 210 force distinct columns at 7. Both use a single digit at 5. On quarter 1 the class of 40 covers both targets wherever active, so delete their traces there. This deletes only 70 in $R_0$ and both classes in $R_1$.

Use [126 in region 1](../force126T/README.md#conditional-theorem), on third 0. Take the quarter $r$ of 88 to be 0, 1 or 3 by permuting the two even quarters together with all finer positions. This quarter is the initial character of each tag. The other character specifies the following three possibilities.

| Case | Location of 270 | Transformed restriction |
|---|---|---|
| X | Even, absent or inactive on the large regions | Odd transformed parity |
| B | In $R_1$ on the same third as 126 | $4\bmod 6$, with ninth 0 in the physical counts |
| C | In $R_1$ on another third | $4\bmod 6$, with ninth 1 in the physical counts |

The odd progression already covered by 6 may be discarded, so an inactive class can receive a nominal small address in X. Permute thirds and their constituent ninths in region 1 to normalize B and C. Only the region is retained for these two classes in mixed prices.

## Physical comparison

On binary eighth $t$ in region $z$ and ninth $j$, let $Y$ indicate the prescribed position. This means $Y=[z=1][j=0]$ in B, $Y=[z=1][j=1]$ in C and $Y=0$ in X. The individual lengths are

```math
\begin{aligned}
1000a &= 200+240[z=0]+40[t\text{ odd}]+200[t\bmod4=1]\\[2pt]
&\qquad+200[z=0][t\text{ odd}]+200Y,\\[2pt]
7b &=[t\text{ even}]+z(1+[3\mid j]),\qquad
11c=1+z+[t\bmod4=r].
\end{aligned}
```

Here 150 contributes 40 thousandths in region 0. No individual contribution is counted for 250. At 7 count 28, 42 and 126 where present, and at 11 count 22, 66 and 88.

Outside quarter 1 apply the [physical bound with one group](../halves02/README.md#one-pair-and-additional-marks), consisting of 70 in region 0 and the pair 70 and 210 in region 1. There are no additional marks at 7 or 11, and $7b+1+z\le5$. With caps $\delta_p$ and $\gamma_p=1/(1-\delta_p)$ the event width is

```math
w=\gamma_5\left(\frac15-\min\left(\frac4{25},(\delta_5-a)_+\right)\right).
```

Thus the joint subtraction in the pure coefficient and at joint rank zero of 5 and 7 before the factor at 11 is $w[H_7(b+(1+z)/7)-H_7(b)]$, with the high coefficient normalized by its rank widths as in the physical bound. Use no mixed intersection credit.

In quarter 1 retain only the individual lengths. Use separate high factors and the [selected mass](../six/events.md#suppression-order-and-events) at 5 bounded by $\min(1,\gamma_5(1-a))$ for the pure coefficient. In particular at $1000a=880$ this bounds the pure factor at 5 by $120\gamma_5/1000$. Use the [weighted test in region 3](../fifth180V/weighted3.md) together with the ordinary test there.

## Mixed prices

In region 0 apply [initial interval compression](../rederive339/README.md#compression-and-one-hand-calculation) to the shortened support of 70. This gives the following local rules.

* In a test lying in quarter 1 put 70 last and set its charge to zero.
* In the test on the half of 60 retain quarter 3 only, of binary width $1/8$. Use binary depth 3 at 70.
* In a whole-region test the binary width of 70 is $3/8$. It occupies every rank at least two and half the strip of exact rank one. On this strip all the other compressed supports are constant at each ternary rank. The rank-zero discount multiplies only costs involving labels prime to 5, so this cost is identical on the two halves of the strip. Hence [as in the three-quarter calculation](../sixQuarters/README.md#three-quarters-in-a-mixed-test), average all prices with 70 at depths 1 and 2, using the same order and rounding every average upwards.
* Every other test retains the entire support inside the test, with ordinary prices.

In region 1 the chosen tests either lie entirely in quarter 1 or avoid it. In the first case move both 70 and 210 to the end and set both charges to zero. In the second the conditions have identical support on the test and $2\gamma_7/7\le1$. Use [the grouped price](../group420/README.md#grouping-the-targets) with both targets first, charging their constant to 70. No partial support of this pair is needed. The underlying addresses of 70 and 210 remain fixed throughout. This treatment uses the actual placements and requires no reassignment on any fibre.

The nine positive comparisons exclude all three alternatives for 270. A redundant 270 could be deleted without changing any hypothesis, giving case X, which also proves privacy.

## Verification

The [verifier](check.py) uses six integer weight lists for 1,247 tests including multiplicity. B and C use the same lists with recalculated prices. The minimum normalized floor is 5298915115 units of $10^{-15}$ in `3C` in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 283,248 projected residues and 23,292 cells with multiplicity. In region 1 it finds 63 omissions and 270 grouped tests. In region 0 the 45 tests with depth 3 at 70 and the four interpolated tests have their [individual prices checked by direct integration](split.py). See [the calculation](split.txt). The [normalization check](directions.py) enumerates 120 possibilities. An [independent integration](review.py) also checks all 265,738 prices at both large regions including multiplicity. There are 18 differences by one unit upwards due to the order of rounding. See [the results](review.txt).

Use [the external inputs](../choice389/README.md#replay) and [ordinary evaluators](../more198Z/README.md#replay), building [the paired evaluator](../pairedFast/README.md#reproduction) for both modes. In this directory with assertions enabled run

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B directions.py | diff -u directions.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
python3 -B audit.py | diff -u audit.txt -
python3 -B split.py "$NOTE25" "$UPDATE" --signed | diff -u split.txt -
~~~
