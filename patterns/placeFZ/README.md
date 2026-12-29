# Four necessary locations in 0100000

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and estimates](../trim88/README.md#conditional-theorem) and word `0100000`. In original coordinates let $R_0,R_1$ be the progressions of 30 and 42 modulo 6 respectively.

**The classes at 126 and 210 lie in $R_1$. Each of 270 and 330 lies in $R_0$ or $R_1$. All four classes occur and have private points.** In particular the residues at 126 and 210 each differ from that of 42 modulo 7. Otherwise the class in question would be contained in 42, since both residues agree modulo 6.

## Proof

Use [branch F](../odd250Z/README.md), which places 150 in $R_0$ and 100 and 250 on the original odd parity. In the transformed coordinates charge 10, 22, 28, 40, 70, 88, 100 and 250 across both large regions. Charge 30, 60, 66 and 150 in region 0, and 42 in region 1. In particular 88 keeps its full charge in both regions. No hypothesis about the location of its private points is needed.

Apply the [whole-region comparison](../joint0003/README.md#the-binary-calculation) in the [35 geometries](../loss0100/README.md#geometry). Use the same binary discounts as in `F`. At 5 the extra compulsory lengths are $1/25$ from 150 throughout region 0, $1/25$ from 100 on its binary half of both large regions and $1/125$ from 250 throughout both large regions. There is no compulsory length from 126, 198, 210, 270 or 330. Assign an absent class among these five a nominal small destination. Its zero charge is bounded above by the charge there.

The first field of each filename is the label being tested. The [rules](rules.py) impose the following restrictions in addition to the geometry and the location of 198.

| Label tested | Regions allowed in the test | Additional restrictions | Geometries split by 198 | Files |
|---|---|---|---:|---:|
| 210 | 0, 3, 5 | None | 1 | 37 |
| 270 | 3, 5 | None | 2 | 39 |
| 330 | 3, 5 | None | 10 | 55 |
| 126 | 0, 3, 5 | 210 in 1 and 270 in 0 or 1 | 26 | 87 |

The middle field gives the permitted regions of 198. For each row and geometry there is either one file with `0135` or three with `0`, `1` and `35`. The last field denotes the geometry. The label 198 stays in the mixed comparison. All location restrictions apply to the sum of the weighted prices for each label.

The [integer calculation](replay.txt) enumerates the tested destinations and maximizes over unrestricted labels. The [rational calculation](confirm.txt) maximizes the combined charges over each file's allowed destinations. The 218 files contain 12,898 regional tests and 22,433 shape records. The integer calculation uses 1,837 comparisons. The minimum normalized lower bounds, rounded down in units of $10^{-15}$, are 2,164,015,618 and 2,164,015,621, both in `330-0-555T`. Every bound is positive, contradicting the nonpositive comparison required for a cover in the tested case.

The first three rows therefore establish their restrictions independently. The fourth row then establishes the location of 126. Its calculation allows every destination of 330. Absence of each of the four classes was included in the corresponding exclusion. Removing any redundant one would preserve the word, the frame and the prescribed pair and give the forbidden case of absence. This proves the private-point assertions.

## Assignment counts

The [audit](audit.txt) enumerates $2048\cdot4^5=2097152$ assignments to the six geometry coordinates and the five labels 198, 210, 270, 330, 126. The exclusions overlap. Exactly $2048\cdot4\cdot1\cdot2\cdot2\cdot1=32768$ assignments satisfy all four necessary restrictions. The tuple count in each replay line includes only the geometry coordinates and the labels restricted by the file, with four choices for 198 when it is unrestricted. Adding those counts gives 106,496.

## Reproduction

Use the [external inputs](../choice389/README.md#replay). From this directory run

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py
~~~

Compare the price calculations with the archived transcripts before auditing. The first two commands accept a final `--fast` for the [optional helpers](../col88/README.md#reproduction).
