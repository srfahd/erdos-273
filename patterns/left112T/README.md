# An odd residue at 112 using the available singleton mass

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements of the comparison at 250](../left250T/README.md#conditional-theorem). Thus the geometry is `555T`, orientation `111`, 150 is in the progression $R_0$ of 30, 210 is in the progression $R_1$ of 42 and the two witness sets are `023` and `0123` respectively.

**If 270 lies in $R_0$, the class at 112 occurs and has odd residue.**

## Proof

Use [odd 250](../left250T/README.md) and [the placements of 330](../left330T/README.md) and [198](../left198T/README.md) in $R_1$. Suppose 112 is absent or even, assigning a nominal even address if absent. In transformed coordinates use odd parity at 112. Use even parity at 250 and 280, residue 0 modulo 6 at 270 and residue 4 modulo 6 at 198 and 330.

Adopt [the physical comparison at 330](../left330T/README.md#proof) with the nine choices of the quarter $r=0,1,3$ of 88 and region and half $vh=00,10,11$ of 420. Additionally mark 330 at 11 in region 1 as in [the joint bound](../halves02/README.md#one-pair-and-additional-marks). Use 198 only in the mixed prices. Leave the quarter of 280 free and use no mark for it.

### A smaller pure coefficient and a zero measure

Let $Y$ be ninth zero of region 0 occupied by 270. Write $a$ for the compulsory singleton length at 5 and $A\ge a$ for the length including optional labels. Only three types of fibre have $1000a>800$. All are in region 0. For cap $\delta_5=D/1000$, use [the selected singleton mass](../six/events.md#suppression-order-and-events)

$$
m=\min(1,\gamma_5(1-A)_+)\le M=\frac{(1000-1000a)_+}{1000-D}.
$$

On quarter 1 of $Y$, $1000a=1048$ and $m=0$. There are five compulsory rows from 10, 30, 40, 60 and 270. In the local choice omitting 150 one may put these rows on all five digits. Equivalently the [singleton excess](../rows180/README.md#the-physical-lengths) allows the zero measure, retaining the excess credit of 48 in thousandths before scaling. **Set every high and pure coefficient on this fibre to zero before sorting.**

On quarter 1 outside $Y$ we have $1000a=848$. On quarter 3 of $Y$ we have $1000a=888$. Here the only marked event is 70. There is no compulsory singleton at 7 and no mark at 11. The event has capacity $w_1(A)=v_5=\gamma_5/5$, so its [enlargement](../q0180/enlargement.md) fills the selected measure. The pure coefficient is at most

$$
M(1-B_1)(1-C_0)
$$

in the notation of the joint bound. Indeed at every selected point of the 5-space the conditional pair mass is bounded by the product of these two widths. The earlier coefficient uses $v_5$ instead of $M$. Multiply it by $(1000-1000a)/200$. Keep the earlier high coefficients on these fibres.

These are restrictions on the physical measure for the complete list. All other physical bounds and the mixed prices on prefixes remain unchanged, including the capped bands at 5 and the mixed intersection savings. Apply [the usual rank sorts](../six/README.md#compression-and-verification) after the change. All nine margins are positive, excluding the proposed address.

## Verification

The [verifier](check.py) reads [integer weights](weights.gz) on 570 regional tests including 211 grouped tests. The smallest certified margin in units of $10^{-15}$ occurs at `3-00-112` and is 11789978194 in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 283,248 projected residues, physical and rank profiles, mixed support lengths, averaged requests and grouped prices. It also checks that the [excess of 48 alone](../left330T/README.md#proof) suffices as the mixed credit in all nine comparisons.

Use [the external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
