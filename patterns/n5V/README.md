# Charging a fraction of the rank-one interval for 70

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the hypotheses of the quarter theorem](../quarterDistinctV/README.md#conditional-theorem) and suppose that 270 lies in $R_1$. Thus we are in word `0100100`, geometry `555T`, orientation `111`, with 150 in $R_0$, 210 in $R_1$ and distinct digits of 70 and 210 modulo 5.

**The digit of 70 modulo 5 differs from that of 150.** Consequently it is either the digit of 40 or that of 60 by [the five-digit description](../private32V/README.md#conditional-theorem).

## Proof

Suppose 70 and 150 share their digit. By [the first witness in quarter 1](../locate270T/quarter.md), 100 and 150 have this digit and occupy distinct lifts modulo 25. By [the quarter theorem](../quarterDistinctV/README.md#proof), fix 88 in quarter 3. As in that proof we may take 112 in eighth 0 and use ninth 0 or 1 for 270 after taking third 0 for 126. Use the same positions, physical counts and charges as in that proof except for the following changes in region 0.

### A fractional charge at 5

The tests in region 0 each lie in one half. Set $r=1$ on the half of 28 and $r=2$ on the other half. The active 150 and, in the second case, 100 exclude $r$ lifts from the digit of 70 throughout the test. Write $a$ for the compulsory sum of individual lengths at 5. All these tests have $\delta_5\le 448/1000\le a$ and hence use no suppression on the full physical list. Write $\gamma=1/(1-\delta_5)$ and $v=\gamma/5$. The event of 70 at 5 has mass at most

$$
w=(5-r)\gamma/25.
$$

Indeed each remaining lift has mass at most $\gamma/25$. Enlarge the event to mass $\min(m,w)$ as in [the enlarged event construction](../q0180/enlargement.md#the-physical-construction), where $m$ is the selected singleton mass. Count one extra requirement at 7 there. The event used for the initial interval bound now has upper length $w$, with all other upper lengths unchanged.

For the mixed comparison take the ordinary price list with weight $1-r/4$ and a second list with weight $r/4$. In the second list give 70 exponent **two** at 5 instead of one, retaining its original admissible positions, its other exponents and its place in the order. The change is only in the cost function. In particular no new label is assigned to the cover.

To prove this rule, on the full list all positive-depth inputs on the 5-axis other than the marked event have comparison lengths $\gamma/5^k$ for positive integers $k$. Between $\gamma/25$ and $\gamma/5$ the active set of those inputs is constant. The marked event is active on fraction $1-r/4$ of this interval and its status off the interval is common to the two lists. Thus the loss integrated over comparison intervals equals the stated mixture. The [constant term at rank zero](../loss0100/README.md#constant-term-at-rank-zero) is unchanged because 70 is divisible by 5 in both lists. Each list separately uses the [ordinary increasing differences argument](../rederive339/README.md#singleton-loss-and-spare-capacity) on all sublists, including the usual possible suppression at prefixes. In the second list 70 is no longer a depth-one target. We need the mixture identity only on full physical lists. Since $r$ is constant throughout the test we can compress, telescope and take the mixture of the resulting charges.

### High and pure bounds

Put $U=1-H_5(a)$, $V=1-H_7(b)$, $Y=1-H_7(b+1/7)$ and $W=1-H_{11}(c)$ with the [usual compulsory lengths](../union126/README.md#proof). The possible values of $1000a$ are 448 on the first half, 688 in quarter 3 and 888 in quarter 1. Set $T=w$ in the first two cases and $T=U$ in quarter 1. Outside the enlarged event the mass is at most $U-T$. In the first two cases this follows from $m\le U$. In quarter 1 we have $m\le\gamma(1-a)=112\gamma/1000\le w$, so all the selected mass is on the enlarged event.

Use $((U-T)V+TY)W$ for pure labels. For high charges at joint rank zero of 5 and 7 before the factor at 11 use

$$
\max\lbrace 0,(U-v)(V-v_7)-T(V-Y)\rbrace .
$$

This follows by the [signed bound for short parts](../six/events.md#high-and-pure-bounds) with mass limits $U$ on the whole space and $U-T$ outside the event. The other ranks keep their ordinary separate factors. The two comparisons are positive, giving the contradiction.

## Verification

The [verifier](check.py) uses the same weights in the two cases, recomputing the region 1 prices. The [audit](audit.txt) checks 36 transports, 62,944 residue projections, 5,076 physical cells with multiplicity and the interval fractions on each affected test. Each case uses 146 tests including 32 in region 0. The minimum normalized floors in units of $10^{-15}$ are 2839261428 in [fast mode](fast.txt) and 2839261431 in [signed mode](signed.txt).

With [the same external inputs and evaluators](../batchDistinctV/README.md#verification), run in this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
