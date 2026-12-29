# A private point of 70 in both large progressions when 100 is absent or even

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and estimates](../trim88/README.md#conditional-theorem) and word `0100100`. Use the original coordinates and denote the residue at modulus $m$ by $a_m$. Write $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively. A private point belongs only to its own class.

**If 100 is absent or even, then 70 has a private point in each of $R_0$ and $R_1$.** Consequently $a_{70}$ differs from $a_{30}$ modulo 5 under this hypothesis. The necessity of an odd 100 without the private point assumption is left open.

## Proof

The [private point theorem for region 1](../near0100/README.md) already gives a private point in $R_1$ without using 100. Suppose 70 has no private point in $R_0$. The [exchange at 210](../near0100/README.md#consequences-at-210) forces 210 to occur in $R_1$. In particular this location is used only under the supposition being contradicted.

Repeat the [whole-region comparison](../near0100/README.md#proof) with three changes.

1. Charge 70 only in $R_1$. In $R_0$ all points are covered by other labels, so the active sublist bound applies after dropping 70. This leaves unchanged the compulsory singleton lengths at 5 for [branch J](../joint0003/README.md#the-binary-calculation).
2. Restrict 210 to $R_1$.
3. Charge 100 only in the two small regions. An even 100 misses both odd large regions, and the same charges bound a missing 100. No extra compulsory length is imposed for 100.

Keep all 35 [geometries](../loss0100/README.md#geometry) and impose no further restrictions on 150 or 250. The 35 files give 878 regional tests, of which 200 are in $R_0$, and 3,819 shape records. The [integer replay](replay.txt) checks 64 sets of restrictions, and the [rational calculation](confirm.txt) maximizes charges label by label. The [audit](audit.txt) covers all 2,048 nominal assignments of the six geometry coordinates. The minimum normalized floors are 2579382904 and 2579382905 units of $10^{-15}$, both in `330`. Their positivity contradicts the nonpositive comparison required for a cover. Finally, if 70 agreed with 30 modulo 5, its entire trace in $R_0$ would lie in 30.

## Consequences at 420

In `0100100`, **if 70 and 28 agree modulo 7, then 420 occurs and has a private point**, regardless of 100. Indeed, the trace of 70 in $R_1$ is a class modulo 210 and splits into two classes modulo 420. The odd class at 28 contains exactly one half when the digits agree, since $\gcd(210,28)=14$ and $\operatorname{lcm}(210,28)=420$. A missing or redundant 420 could be placed over the other half. This preserves the word and removes every private point of 70 in $R_1$, a contradiction.

If 100 is absent or even, **the same conclusion holds when 70 and 60 agree modulo 5**. Use $R_0$ and $\gcd(210,60)=30$, since 60 lies in $R_0$ and $\operatorname{lcm}(210,60)=420$. In this case if also 70 and 28 agree modulo 7, then $a_{28}\equiv a_{60}\pmod 4$. Otherwise they cover opposite halves in $R_0$, contradicting the theorem.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and run here with assertions enabled. Both calculations accept a final `--fast` after building the [optional accelerators](../col88/README.md#reproduction). Compare the first two outputs to the archived transcripts before auditing.

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py
~~~
