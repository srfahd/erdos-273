# Four gap residues modulo 2100 in 0100100

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) and word `0100100`. Write $C_m$ for the class at modulus $m$ and $a_m$ for its residue in the original coordinates. Write $R_0,R_1$ for the progressions modulo 6 containing $C_{30},C_{42}$ respectively. A private point belongs to just one class.

* Suppose 100 has an odd residue and $C_{210}$ lies in $R_1$. **Deleting $C_{100}$ and just the part of $C_{70}$ in $R_0$ leaves uncovered points in at least four distinct residues modulo 2100.**
* If 70 has no private point in $R_0$, the preceding hypotheses hold and **the private points of 100 occupy at least three residues modulo 2100 and at least two residues modulo 7**. In particular $a_{100}$ differs from $a_{10}$ modulo 5.

## Charging the gaps

Assume the first set of hypotheses. Delete the indicated sets and suppose the uncovered points, called gaps, occupy at most three residues modulo 2100. Every gap is odd. It lies in $R_0$ or $R_1$ because 6 covers the remaining odd progression. Each residue modulo 2100 is confined to a single such region.

In a [whole-region comparison](../near0100/README.md#proof) let $d_5,d_7$ be the caps in thousandths and write $\gamma_p=1000/(1000-d_p)$. The extra price of one gap residue in its region is at most

$$
\frac{\gamma_5\gamma_7}{2100}.
$$

Indeed $2100=4\cdot3\cdot25\cdot7$. The binary and ternary conditions have uniform mass at most $1/12$ on any retained domain, with mass measured relative to the full grid. At each such point the weight on the residue modulo 25 is at most $\gamma_5/25$. Conditional on this coordinate the [pair bound](../rederive339/README.md#pair-loss) gives at most $\gamma_7/7$ for the residue modulo 7. Later steps preserve these marginals. Adding this price in the [union bound](../rederive339/README.md#2-a-test-and-its-loss-inequality) suffices even if only part of the residue consists of gaps. This is a charge for the exceptional set. There is no assumption that 2100 is an admissible modulus.

Let $T_z$ be the sum of these one-residue prices with the test weights for region $z$. The total gap charge is at most $3\max(T_0,T_1)$, since each of the at most three residues contributes either $T_0$ or $T_1$ as an upper bound.

## Remaining charges and verification

Use all [35 geometries](../loss0100/README.md#geometry) on 108, 162, 486, 96, 192 and 256. Charge 10, 22, 28, 40 and 88 on both large regions. Charge 30 and 60 on region 0, and 42, 66, 70 and 210 on region 1. Omit the ordinary price of 100 everywhere. The [sublist bound](../rederive339/README.md#compression-and-one-hand-calculation) applies with the full mixed orders. Neither omitted label contributes to the compulsory lengths at 5 from 10, 30, 40 and 60, so the [binary calculation for branch J](../joint0003/README.md#the-binary-calculation) still applies. No further restrictions on other labels are used.

The [integer calculation](replay.txt) reuses the vacant slot of 100 to store the upward-rounded price of three exceptional residues. It makes that slot a choice of a single region, so that maximization after summing prices gives the required bound. The [rational calculation](confirm.txt) computes $3\max(T_0,T_1)$ separately. The [audit](audit.txt) enumerates all 2,048 nominal assignments and compares the transcripts. Across 35 files the two calculations use 1,374 regional tests and 3,842 shape records. Both minimum normalized margins round down to 24870154884 units of $10^{-15}$ on `555D`. Every margin is positive, contradicting the nonpositive comparison required for a cover.

## Consequences for private points

Now suppose 70 has no private point in $R_0$. Then [100 occurs with an odd residue](../trace100/README.md) and [210 occurs in $R_1$](../near0100/README.md#consequences-at-210). A gap outside $C_{100}$ would have been a private point of 70 in $R_0$. A gap inside $C_{100}$ is a private point of 100 unless it also lies in $C_{70}\cap R_0$. The triple intersection is empty or a single residue modulo $\operatorname{lcm}(100,70,6)=2100$. Thus at least three of the four gap residues contain private points of 100. This accounts for a shared point that could become private to 70 on deleting 100.

For a fixed residue modulo 7 and a fixed one of $R_0,R_1$, $C_{100}$ gives at most one residue modulo 2100. At least two residues modulo 7 occur among its private points. Also $C_{100}$ cannot lie inside $C_{10}$, giving the inequality modulo 5.

If $a_{100}\not\equiv a_{70}\pmod 5$, all four gap residues contain private points of 100. If $a_{100}\equiv a_{30}\pmod 5$ or $a_{100}\equiv a_{60}\pmod{20}$, all of $C_{100}\cap R_0$ is already covered by 30 or 60 respectively. In this case all four gap residues give private points in $R_1$, with **four different residues modulo 7**.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and run in this directory with assertions enabled. Both main calculations accept a final `--fast` after building the [optional accelerators](../col88/README.md#reproduction).

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py
~~~
