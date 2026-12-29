# Private points of 70 in both binary halves of the progression of 42

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) and word `0101100`. Use the original coordinates and denote the residue at modulus $m$ by $a_m$. Let $R_0,R_1$ be the progressions of 30 and 42 modulo 6 respectively. Assume 210 is in $R_0$.

**The private points of 70 in $R_1$ occupy both odd residues modulo 4.** In particular the [common digit of 70 and 210 modulo 5](../digitL/README.md) differs from that of 60. Also **420 is necessary, has a private point and meets neither 70 nor 210**.

## Proof

Use [the placement of 126](../loc126L/README.md), so 126 lies in $R_1$. Use the [ordinary price comparison](../digitL/README.md#prices-before-using-the-digits) in all 35 geometries, including its locations of 100, 150 and 250. Leave all other labels free subject to the frame, word and geometry. No digit or coincidence restriction is required in this calculation.

Suppose there is a binary half of $R_1$ without a private point of 70. There the other classes alone suffice. On the other half retain 70. In a whole-region test on region 1 this replaces the binary condition of 70 by one residue modulo 4 instead of one modulo 2. Its other conditions are unchanged. This is a restriction inside one test and does not require the admissibility of a new modulus. In particular 70 is still charged normally in region 0.

Each retained row of region 1 has full binary width. The [initial interval comparison](../rederive339/README.md#compression-and-one-hand-calculation) uses only the length of the new binary condition. Hence 70 is present on the compressed diagram exactly at binary ranks $a\ge2$ in region 1, for either choice of the half. The [binary discount](../joint0003/README.md#the-binary-calculation) remains valid since the label at 70 contributes no compulsory singleton length at 5. The sublist prime to 5 is unchanged. The high, pure and unlisted prices are unchanged as well.

The [integer calculation](check.py) updates the binary depth for the ordinary mixed order in region 1. The [rational calculation](confirm.py) excludes 70 at binary rank one in the independent event kernel. Its fast version sets the binary threshold in the signed accelerator. The [audit](audit.txt) covers the 2,048 nominal assignments and both choices of omitted half.

The 35 files give 64 checks of 1,355 regional tests with 3,910 shape records. The [integer replay](replay.txt) and [rational replay](confirm.txt) give minimum normalized floors of 2291618665 and 2291618666 units of $10^{-15}$ in `553B`. Their positivity contradicts the comparison required for a cover.

If 70 agreed with 60 modulo 5, all of its points in $R_1$ on the half of 60 would lie in 60. This contradicts the theorem.

## The class at 420

The trace of 70 in $R_1$ is a class modulo 210. Each of its two halves is one class modulo 420 since $\operatorname{lcm}(70,6,4)=420$. A missing or redundant 420 could be placed over either half, preserving coverage, the word and the location of 210. This is admissible since 421 is prime and contradicts the theorem. Since 70 and 210 both divide 420, any intersection with either would make 420 redundant.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and run here with assertions enabled. Both main commands accept a final `--fast` after building the [optional accelerators](../col88/README.md#reproduction).

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py
~~~
