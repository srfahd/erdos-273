# Locating 270 on the large parity in 555T for 0100100

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0100100` and [geometry `555T`](../loss0100/README.md#geometry). Write $R_0,R_1$ for the original progressions of 30 and 42 modulo 6 respectively. Assume 70 has no private point in $R_0$. Then **270 must occur in $R_0$ or $R_1$**. Both placements remain open here.

## Proof

Use [the placement and common-digit results](../other0100/README.md). In particular 150 lies in $R_0$, the classes at 126 and 210 lie in $R_1$, and the residues of 70 and 210 agree modulo 5 and differ modulo 7. These facts apply in all eight orientations. The charge of 70 in $R_0$ may be omitted by hypothesis. This leaves coverage of that progression by the other classes.

Suppose 270 is absent, inactive or on the small parity. Assign its charge to the small parity. In the [transformed regions](../routes389/README.md#proof) this permits either small region, leaving both large regions free of a compulsory length from 270. Take the orientation $s,h,p$ of 40, 60 and 100 relative to 28, as in [the two-digit proof](../other0100/README.md#cases). Test each orientation from 000 through 110 without restricting 250. In orientation 111 put 250 on the small parity in case C and on the large parity in case X. A missing 250 can be charged in C.

Use the same physical lengths before the common digit in the large regions $z=0,1$. With $q$ the binary eighth and $j$ the ternary ninth, normalize 126 to the first third in region 1.

```math
\begin{aligned}
1000a &= 200+240[z=0]+8[\mathrm{X}]+40[q\bmod2=p]\\[1pt]
      &\quad +200[q\bmod4=s]+200[z=0][q\bmod2=h],\\[1pt]
7b &= [q\text{ even}]+z(1+[3\mid j]),\qquad 11c=1+z .
\end{aligned}
```

In region 0 take ordinary separate factors at 5, 7 and 11. Keep the full order for the mixed comparison. Set the price of 70 to zero there by the [sublist bound](../rederive339/README.md#compression-and-one-hand-calculation). In region 1 take the [enlarged event bound](../six/events.md) with two targets on one digit and no additional events for 330 or 420. Group 70 and 210 at mixed prices when $2v_7\le1$. Use the [binary tests through depth four](../octQ0/README.md#tests-at-depth-four) and the original diagrams and prices on the small side. No extra intersection or overlap credit enters these nine comparisons.

Each floor is positive and contradicts a necessary nonpositive comparison for a cover. This proves the claimed placement. It does not by itself prove a private point of 270 in the original covering, since deleting a redundant 270 could produce new private points of 70 in $R_0$.

The [exchange argument](exchange.md) shows that we may choose a cover in this subcase with a private point of 270 and with 28 avoiding the two digits at 7.

## Verification

The [verifier](check.py) uses 850 regional tests, omits the charge of 70 in 200 tests and groups the pair in 229. The [audit](audit.txt) checks 64 nominal binary choices, 283,248 projected residues and 30,222 physical cells with multiplicity. The minimum normalized floor is 2150145654 in units of $10^{-15}$ in both the [fast](fast.txt) and [signed](signed.txt) calculations, in case X.

Use the [external inputs](../choice389/README.md#replay) and [ordinary price evaluators](../more198Z/README.md#replay). The archived runs use the [grouped evaluator](../pairedFast/README.md). Omit `--paired` to replay all grouped prices with Python integers. The minimum was also recalculated that way. Run here with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" --paired | diff -u "$mode.txt" -
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" --minimum
done
~~~
