# The parity of 100 in 0100000

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and external estimates](../trim88/README.md#conditional-theorem). In word `0100000`, **100 must occur with an odd residue and a private point.** Its residue differs from the residue of 10 modulo 10. This conclusion requires no placement of 126 and no relation between the residues at 66 and 88.

## Proof

Use the [35 geometries](../loss0100/README.md#geometry) and the [whole-region comparison](../joint0003/README.md#the-binary-calculation). Label the two odd progressions of 30 and 42 by 0 and 1 and the small regions by 3 and 5. The word puts 60 and 66 in 0. The odd class at 88 is charged in **both** 0 and 1, even if part of it is already covered. The mixed label 126 retains the maximum over its possible regions.

Suppose 100 is absent or even. Allow it its full charge across both small regions. Use `J` throughout, so **none** of 100, 150 and 250 imposes a compulsory length at 5. The [first replay](replay.txt) enumerates four regions for 150 and two parities for 250. The [second replay](confirm.txt) maximizes their combined test charges independently. Thus both allow all placements, including a zero contribution by an absent class.

The [audit](audit.txt) checks $2048\cdot4\cdot2=16384$ assignments against the 35 certificates. They contain 1,704 regional tests and 5,241 shape records. The two minimum normalized lower bounds, rounded down in units of $10^{-15}$, are 212787480124 and 212787480125, both in `J-LSX`. Each is strictly positive, contradicting the necessary nonpositive comparison.

Removing a redundant 100 preserves the word, the frame and the pair. This would give the excluded case of absence. In particular 10 cannot contain the class at 100.

## Reproduction

Use the [external inputs](../choice389/README.md#replay). From this directory run

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py
~~~

Compare the first two outputs to the archived `replay.txt` and `confirm.txt` before auditing those files. Append `--fast` to the first two commands for the optional [Note 25](../case375/README.md#replay) and [mixed](../loss0100/FAST.md) helpers respectively. The three scripts reuse [the original checks](../joint0003/README.md) and [the assignment audit](../force126/audit.py) with the word and parity specified explicitly.
