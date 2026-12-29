# A private point of 70 in each large region in 0100000

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and estimates](../trim88/README.md#conditional-theorem) and word `0100000`. Use the original coordinates and denote the residue at modulus $m$ by $a_m$. Write $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively. **The class of 70 has a private point in each of $R_0$ and $R_1$.** In particular its digit modulo 5 differs from that of 30.

## Proof

The [exchange at 210](../exchange0000/README.md#the-digits-at-7) gives a private point in $R_1$. Suppose that there is none in $R_0$. Every point of that progression is then covered by the classes other than 70.

Use the [known locations](../frontier0000/README.md#conditional-theorem). In the transformed coordinates take 30, 60, 66, 150 in region 0 and 42, 126, 210 in region 1. Charge 10, 22, 28, 40, 88, 100 and 250 in both large regions. Each of 198, 270 and 330 is in one of the two regions, independently. Leave 396 unrestricted.

Use the [whole-region prices of branch F](../joint0003/README.md#the-binary-calculation). In region 0 apply the [mixed sublist bound](../rederive339/README.md#compression-and-one-hand-calculation) to the active list with 70 removed. The ordinary full order still gives valid prices for the remaining labels. The compulsory lengths at 5 are unchanged since 70 also involves 7. Charge 70 only in region 1. This comparison does not require the [common digit theorem](../digit0000/README.md) or any hypothesis on the digits of 70 and 210.

The 35 files contain 2,678 regional tests, including 421 in region 0, and 3,833 shape records. The [integer replay](replay.txt) and [rational replay](confirm.txt) give minimum normalized floors of 136356319045 and 136356319046 units of $10^{-15}$, both in `555T`. The [audit](audit.txt) covers all 16,384 nominal assignments from the geometry and the region choices of 198, 270 and 330. Positivity contradicts the nonpositive comparison required for a cover and proves the private point in $R_0$. If $a_{70}$ and $a_{30}$ agreed modulo 5, the trace of 70 in $R_0$ would be covered by 30.

## Consequences

The [common digit](../digit0000/README.md) of 70 and 210 modulo 5 differs from the digits of both 10 and 30. Deleting 70 and 210 exposes gaps in exactly three residues modulo 210. They are the two traces of 70 in $R_0,R_1$ and the class of 210 in $R_1$. These residues are distinct by the two regions and the different digits modulo 7. Each contains at least one private point of the relevant class, and the third odd progression modulo 6 is covered by 6.

If 420 is absent, the gaps occupy **all six lifts modulo 420**. Indeed if all private points in any one of the three traces lay in a single lift, insert 420 on that lift. This is allowed since 421 is prime and the frame and word are unchanged. The resulting cover would lack the required private point in that trace. The argument is the [two-lift argument](../join210/README.md#consequences-for-the-gaps) with the private points established here. In particular the common digit modulo 5 then differs from the digit of 60, which otherwise covers one of the two lifts of 70 in $R_0$.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and run here with assertions enabled. Both calculations accept a final `--fast` after building the [optional accelerators](../col88/README.md#reproduction). Compare the first two outputs to the archived transcripts before auditing.

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py
~~~
