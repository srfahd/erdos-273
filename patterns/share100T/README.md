# The common digit at 5 when 270 lies with 42

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Use [the placement of 270 with 42](../right270T/README.md) in orientation `111` with witnesses `023` and `0123`. Thus 250 is odd, 198 and 330 lie in region 1, 280 is odd, and 420 lies in region 1 or in region 0 on the half of 28. Write $G$ for the common digit of 70 and 210 modulo 5.

**At least one of 100 and 150 differs from $G$ modulo 5.**

For the proof assume that both use $G$.

## Physical data

Use [the marks and widths](../even270T/README.md#proof) with $S=1$, $K=D=0$ and add $200[z=1][j=k]$ to $1000a$ for 270. Keep the mark for 330 at 11 in region 1. Prescribe only the region of 198 in the mixed prices and omit its physical count. Give 280 only its parity restriction. Here $k$ is the ninth of 270 in region 1, with 126 on third zero. Only its third matters, so $k=0,1,2$ cover all nine possibilities up to permutations within thirds. Take maxima of the high and pure terms and minima of the credits for each test. The mixed bands at 5 are independent of this choice after sorting. The two lifts of 100 and 150 are distinct modulo 25 by [the two halves](../close13/README.md).

Let $d$ be 1 in region 0 except in quarter 3 where it is 2. In region 1 let $d$ be 1 on odd eighths and 0 otherwise. Outside quarter 1 of region 0 these are counts of distinct forbidden lifts of $G$. On quarter 1 of region 0 the local choice permitting omission of 150 may destroy the digit agreement. Nevertheless the compulsory singleton length is at least $0.84$ there. Thus the selected mass on the whole 5-space is at most $4\gamma_5/25$, sufficient for $d=1$ for any digit of 70.

## Shortening the first event

Use notation from [the event comparison](../six/events.md) and [the extension to several marks](../halves02/README.md#one-pair-and-additional-marks). For a test in region 1 without grouped prices leave all formulas unchanged. Otherwise the first event is the single label 70 in region 0 or the group 70 and 210 in region 1. Put $g=1+z$, and write $A$ for the actual singleton length including optional labels. Its new capacity is
```math
w_1^\ast(A)=w_1(A)-r(A),\qquad
r(A)=\min\{d\gamma_5/25,\ w_1(A)-\gamma_5/25\}.
```
Indeed, the forbidden lifts already bound the digit mass by $(5-d)\gamma_5/25$. Spend up to the usual first suppression on this reduced mass bound, stopping at $\gamma_5/25$. This is feasible because the extra reduction from the forbidden lifts costs none of the spare capacity of the remaining 5-space. If $A<\delta_5$ the available mass before suppressions is at least $1+\gamma_5(\delta_5-A)$, and after the free reduction the sum of all suppressions is at most $\gamma_5(\delta_5-A)$. For $A\ge\delta_5$ no paid suppression is needed. The bound also holds in the special quarter above since there $A>\delta_5$.

Use the same enlarged events as before, now with the first event of mass $\min(m,w_1^\ast(A))$ where $m$ is the selected singleton mass. Both $w_1^\ast(A)$ and $r(A)$ are nondecreasing in $A$. Thus the first complement has mass at most $U-w_1^\ast(a)$. For the high and pure bounds reduce $J$ by $r(a)(B_g-B_0)$ and form the cross term with this new $J$.

The original mixed prices on prefixes are unchanged. To bound the complete physical list, first use the shorter first interval in the comparison by increasing differences for $P^\ast$. Restore the removed width $r(A)$ on the comparison intervals. The number $n$ counts all marks at 7. Throughout that strip all the other marked targets at 7 are present since their assigned widths are at least $w_1(A)$. At these lower inputs the pair function $P$ with no mixed terms between 7 and 11 equals the sum of the two individual losses. Hence by increasing differences restoring the group increases $P^\ast$ by at least $(1-C)(B_n-B_{n-g})$ there. This uses the untruncated losses in the mixed comparison. We may therefore add
```math
(1-C)r(a)(B_n-B_{n-g})
```
to the usual mixed credit, which is evaluated with the restored widths. The first interval never goes below $\gamma_5/25$. No other assigned interval or mixed price is changed.

## Verification

Use the nine pairs of [positions for 88 and 420](../right270T/README.md#proof). The tag is the quarter of 88 followed by the region and half of 420. The [integer weights](weights.gz) give 971 regional tests, including 198 grouped tests. The minimum floor in units of $10^{-15}$ occurs at `3-10`. It is 7787882884 in [fast mode](fast.txt) and 7787882885 in [signed mode](signed.txt). All nine strictly positive margins contradict the simultaneous agreement.

The [audit](audit.txt) checks 283,248 projected residues and the rank calculations over all nine possible positions of 270. It independently computes the shortened widths with the available capacity and integrates the mixed credit by splitting the comparison intervals at both old and new endpoints.

Use [the external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
