# A private point of 70 in the progression of 42 in 0100100

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and estimates](../trim88/README.md#conditional-theorem) and word `0100100`. Use the original coordinates and denote the residue at modulus $m$ by $a_m$. Write $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively. A private point belongs only to its own class.

**The class at 70 has a private point in $R_1$.** In particular its digit modulo 7 differs from that of 42, and its digit modulo 5 differs from that of 10.

## Proof

Use the [seven-symbol convention](../trim88/README.md#sixteen-exclusions) for 30, 42, 22, 60, 66, 70 and 88. In this word 60 is in $R_0$ and 66 is in $R_1$. The [six remaining words](../force66/audit.txt) require an odd class at 70, since otherwise the sixth symbol could be 3. Use also the [odd classes at 28 and 40](../trim108/README.md) and [the odd class at 88](../finish0103/README.md).

Suppose there is no private point of 70 in $R_1$. Every point there is covered by classes other than 70. In the [35 geometries](../loss0100/README.md#geometry) take whole-region tests. Charge 10, 22, 28, 40 and 88 in **both** large regions, 30 and 60 in region 0, and 42 and 66 in region 1. Charge 70 only in region 0. Keep all destinations for 100, 126, 150, 198, 210, 250, 270, 330, 396 and the other labels subject only to the geometry. No placement information from another word is used.

Use the [binary calculation for branch J](../joint0003/README.md#the-binary-calculation). In a large region $z$ the compulsory singleton lengths at 5 in thousandths are

$$
200(2-z)+200[q=s]+200[z=0,\ q\equiv h\pmod2].
$$

Here $q$ indexes the four binary quarters, 40 is on quarter $s$ and 60 uses half $h$. The [mixed sublist bound](../rederive339/README.md#compression-and-one-hand-calculation) applies to the actual active list without 70 in region 1. Thus the usual price increments from the stored full order remain upper bounds for the other labels. The compulsory lengths and discounts at 5 are unchanged since 70 also involves 7.

The 35 files contain 1,676 regional tests, including 209 tests in region 1, and 3,803 shape records. The [integer replay](replay.txt) enumerates restricted choices and maximizes over unrestricted ones. The [rational calculation](confirm.txt) maximizes the combined charges over each label's allowed destinations. The [audit](audit.txt) covers all 2,048 nominal assignments of the six geometry coordinates. The 64 integer checks and the rational calculation give minimum normalized floors of 2189464914 and 2189464915 units of $10^{-15}$, both in `555B`. These margins are positive, contradicting the nonpositive comparison required for a cover. This proves the private point in $R_1$ and both residue inequalities.

## Consequences at 210

**The class at 210 occurs, has a private point and differs from 70 modulo 70.** If it were absent or redundant, place it on the trace of 70 in $R_1$ without changing 70. This is one class modulo 210 because the odd residues are compatible modulo 2 and $\operatorname{lcm}(70,6)=210$. The result is a cover with the same word but with no private point of 70 in $R_1$, contradicting the theorem. Since 70 divides 210, the two classes must be disjoint.

**If 70 has no private point in $R_0$, then 210 lies in $R_1$.** Place 70 over the old 210 by projection and put 210 on the intersection of the old 70 with $R_1$. All old points of 210 remain covered. Every point of the old 70 in $R_0$ lay in an unchanged class by disjointness, and the remaining odd progression lies in 6. Thus this gives a cover. The new 70 must be odd by the six-word list, so the word is unchanged and the theorem applies. Its private point in $R_1$ belongs to the old 210, since all other points of the new 70 were disjoint from the old 70 and covered by unchanged classes. Since 210 is a multiple of 6 this gives the assertion. Whether 70 must itself have a private point in $R_0$ remains open here.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and run here with assertions enabled. Both calculations accept a final `--fast` after building the [optional accelerators](../col88/README.md#reproduction). Compare the first two outputs to the archived transcripts before auditing.

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py
~~~
