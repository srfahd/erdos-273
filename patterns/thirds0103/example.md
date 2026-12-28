# A local realization in 555T with an uncovered integer

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## What this tests

The [point for whole-region tests](../quarters1103/octaves.md#a-limit-to-whole-region-tests-even-after-this-saving) for `0100103` in `555T` assigns an integral destination to each listed modulus. The [two checks over real caps](../quarters1103/barrier.py) use the ordinary mixed prices of that comparison and the stated increased demand. We check whether the destinations themselves can realize the new digit and private-point constraints in `1110Y`.

**The destinations have a simultaneous realization with the private witnesses below and the 50 units of overlap of the ten displayed labels. The first nonnegative integer missed by this family is 21.** The high variables of the old point are formal weights. The realization gives no high-stage cover and makes no assertion of feasibility for all the new inequalities on quarters.

## Construction in the original coordinates

Take the [frame](../trim88/README.md#conditional-theorem) with residues 10 and 6 at 36 and 72. Choose $R_0$ to be 5 and $R_1$ to be 3 modulo 6. The small regions 3 and 5 are respectively 0 and 4 modulo 6. Place 108, 162 and 486 in small region 5, put 96 and 192 in small region 3, and put 256 on the even parity. This gives `555T`. Use the other 544 integral destinations of [the point](../quarters1103/point.json).

The [construction](example.py) specifies each exceptional residue by congruences and chooses the least admissible representative for all choices left open. It checks the region map for every label. On the odd parity use $q=(x+1)/2$. The half of 28 is even in $q$, the quarter of 40 is 1 modulo 4 in $q$, and the halves of 60 and 100 are odd in $q$. Put 270 in $R_0$ and 198 in $R_1$. Put 112 in the half of 28. The first digits at 5 for 10, 30, 40, 60 and 70 are respectively 0, 1, 2, 3 and 4. The labels 70, 210 and 420 all have digit 4 at 5. Their first digits at 7 are respectively 1, 2 and 3.

For the ten labels in [the overlap table](../quarters1103/octaves.md#scope) count excess multiplicity over the two large progressions in one period of length $16\cdot27\cdot125$. This gives exactly 50. For example, 40 and 270 coincide at 5. The labels 100, 150 and 250 occupy three distinct subdigits over 4.

## Witnesses

The [output](example.txt) gives the modulus, residue, number of witnesses and the actual integers. Every witness is tested for membership in exactly one of the 557 classes. In particular all nine lifts of 30 modulo 270 occur, as do the three lifts of 60 modulo 180, the four available lifts of 40 modulo 240, both large regions for 112, and both halves in the appropriate regions for 70 and 210. The finite search window is used only to find witnesses.

There is also a quantitative check in the common support of 70 and 420 within $R_0$ in the half of 28. Fix $x\equiv 10\bmod 11$. Of the 25 residues modulo 125 over digit 4, discard those congruent to 9 modulo 25 and the residue 14 modulo 125. This leaves 19. For each of these, set the first digit at 7 to 1 for 70 and to 3 for 420. The script checks incompatibility with every other class by the greatest common divisor criterion. Hence all higher digits at 7 and all lifts in the fixed binary and ternary support are allowed for both witnesses.

Each quarter contributes at least $19/50$ of the pairs in the full half. The script checks this against the actual weighted budgets for all three [projection inequalities](../more420/README.md#combining-the-bounds) in this case. This is stronger than checking just the rounded minimum across the cases.

## Reproduction

Run in this directory with the [two external paths](../choice389/README.md#replay). The second command uses the archived certificates and needs no external files.

~~~sh
python3 -B ../quarters1103/barrier.py "$NOTE25" "$UPDATE"
python3 -B example.py
~~~
