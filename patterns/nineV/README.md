# At least nine of seventeen divisors of 25200

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame for the twelve pairs and the estimates of Sergio Pérez](../finish1100/README.md#conditional-theorem). Work in word `0100100`, [geometry `555T`](../loss0100/README.md#geometry), [orientation `111`](../even210/README.md#physical-lengths). Suppose 150 lies in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42.

**At least nine of the following seventeen moduli occur.**
```math
112,180,280,336,400,420,630,700,1008,1050,1200,1800,2520,2800,4200,6300,12600.
```
No assumption on the digits of 70 and 210 at 5 or the witness sets is needed. The assertion holds also after any deletions from this list preserving coverage, since its members do not determine the hypotheses.

## One comparison

Use the [single marked event at 70](../even210/README.md#physical-lengths) in each large region. The physical singleton lengths and high and pure bounds are unchanged. In transformed coordinates use $r\equiv0\pmod6$ for 150 and $r\equiv4\pmod6$ for 210 and [126](../force126T/README.md). These three moduli enter the mixed orders with these supports. No other location is added to the single-mark hypotheses.

Take the weights and stored orders of `555T-111` in [the comparison for 180](../all180V/README.md#proof). Keep the full listed order of all 517 mixed moduli, charging 180 too. Apply no overlap correction. Let $W$ be the sum of regional weights. Write $D$ for weighted demand less all upper charges, including the charge for every listed mixed modulus, and $P_m$ for the charge of $m$ in that sum. Each $P_m$ is the maximum over its permitted addresses **after** summing prices with their regional weights. It includes the division by the price scale $10^{16}$.

For any set $J$ of absent moduli in the displayed list, a cover requires
```math
D+\sum_{m\in J}P_m\le0 .
```
Indeed the [sublist bound](../rederive339/README.md#compression-and-one-hand-calculation) applies with the full orders unchanged. At each step the earlier active labels are a subset of the full preceding labels. By increasing differences the cost of the new active label is at most its full-order increment. Hence one can drop the entire debit of each absent label, retaining all other increments. The single-mark bound retains its compulsory 70 and all compulsory physical lengths. The seventeen labels are mixed, absent from the pure charges and independent of the high and tail bounds.

## Arithmetic

Round $10^{15}D/W$ and each $10^{15}P_m/W$ down separately. The former gives $-881351462776$ in [fast mode](fast.txt) and $-881351462775$ in [signed mode](signed.txt). The nine smallest charges belong to
```math
12600,6300,2800,4200,2520,1800,1200,1008,700
```
and sum to $973329962324$ in both modes. Nine absences would therefore give a lower bound of at least $91978499548>0$, contradicting the inequality. The same computation permits testing any other specified list of absences by its own sum.

## Verification

The [verifier](check.py) replays 102 regional tests. The [audit](audit.py) checks the addresses, the diagrams, the physical factors, the accumulation of the seventeen charges and all 24,310 nine-element subsets. It also recomputes 2,068 prices in pure Python, one order per region. See [the audit transcript](audit.txt).

With [the external inputs and ordinary evaluators](../all180V/README.md#verification), run in this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py --signed | diff -u audit.txt -
~~~

The [second check](reviewNine.py) uses the unrounded charges and, for the least expensive nine absences, moves them to the end of each order. None of the 51,816 surviving increments increases and 236 decrease. See [the transcript](reviewNine.txt).

~~~sh
python3 -Bu reviewNine.py "$NOTE25" "$UPDATE" --signed | diff -u reviewNine.txt -
~~~
