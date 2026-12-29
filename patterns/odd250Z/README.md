# The parity of 250 in 0100000

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and external estimates](../trim88/README.md#conditional-theorem) and word `0100000`. Then **250 occurs with an odd residue and a private point.** Its residue differs from that of 10 modulo 10. Consequently the [placement at 100](../odd100Z/README.md), the [location of 150](../loc150Z/README.md) and this theorem force branch [`F`](../joint0003/README.md#joint-placements).

## Proof

Let $R_0,R_1$ be the progressions modulo 6 of 30 and 42 in the original coordinates. Suppose 250 is absent or even. Use the [35 geometries](../loss0100/README.md#geometry) and the [whole-region comparison](../joint0003/README.md#the-binary-calculation). The classes at 30, 60, 66 and 150 lie in $R_0$, and 42 lies in $R_1$. Charge 10, 22, 28, 40, 70, 88 and 100 across both large regions and 250 across both small ones. In particular 88 retains its full charge in both large regions. The destinations of 126, 210 and 270 are unrestricted.

Use the binary discounts of branch `C` throughout. The compulsory lengths at 5 include $1/25$ from 150 throughout region 0 and $1/25$ from 100 on its binary half of both large regions. There is no compulsory length from 250. All three labels remain in the mixed comparison. Split each geometry by the destination of 198. Branch `C0` puts it in region 0, `C1` in region 1 and `C35` in either small region. The last choice also allows an absent 198, with its zero charge bounded above by a nominal small charge.

The [integer calculation](replay.txt) enumerates the two small destinations separately in `C35`. The [rational calculation](confirm.txt) maximizes their combined test charges. The [audit](audit.txt) covers $2048\cdot4=8192$ assignments exactly once. The 105 vectors give 4,568 regional tests and 10,525 shape records. The 256 integer comparisons and the rational calculation give minimum normalized lower bounds of 378424128 and 378424130, respectively, in units of $10^{-15}$. Both minima occur in `C0-0S`. These positive bounds contradict the nonpositive comparison required for a cover.

Thus 250 occurs with an odd residue. Its deletion would preserve the word and frame, so it has a private point. The residue restriction follows because 10 divides 250.

## An exchange with 150

Delete 150 and 250. **The uncovered integers in $R_0$ must occupy at least two residues modulo 250.** Otherwise use 250 to cover them. Every remaining gap in $R_1$ belongs to the old class at 250. Its projection modulo 50 intersects $R_1$ in a single class modulo 150 by odd parity, $\gcd(6,50)=2$ and $\operatorname{lcm}(6,50)=150$. Put 150 there. The deleted classes were odd, and 6 covers the third odd progression. This preserves the frame and the word, contradicting the [location of 150](../loc150Z/README.md). If 250 agrees with 30 modulo 5, its trace in $R_0$ is covered by 30. The gaps there are then the private points of 150, which must occupy at least two residues modulo 750 since $\operatorname{lcm}(150,250)=750$.

Suppose **250 agrees with 30 modulo 5 and 100 agrees with 250 modulo 50**. Delete 100, 150 and 250. A single class at 150 in $R_1$ covers all gaps there by the common projection modulo 50. The old traces of 100 and 250 in $R_0$ are both contained in 30. Thus the gaps in $R_0$ are again precisely the private points of 150.

Write these points as $a_{150}+150t$. A compatible class modulo 100 selects a row $t\bmod 2$, and a compatible class modulo 250 selects a column $t\bmod 5$. Every row and every column can be selected. If one row met at most one column, putting 100 on the other row and 250 on that column, chosen arbitrarily if necessary, would again produce a cover with 150 in $R_1$. Therefore each row meets at least two columns. In particular **the private points of 150 occupy at least four residues modulo 1500**.

## Verification

Run the following commands here with [the two external directories](../choice389/README.md#replay). Compare the first two outputs to the archived transcripts before auditing. The first two commands accept a final `--fast`, using the [Note 25 helper](../case375/README.md#replay) and the [mixed accelerator](../loss0100/FAST.md), respectively.

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 3
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py
~~~
