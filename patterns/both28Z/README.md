# Two required odd classes at multiples of 28

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and estimates](../trim88/README.md#conditional-theorem) and word `0100000`. **Each of 112 and 196 occurs with an odd residue and has a private point.** In particular neither residue agrees with that of 28 modulo 28.

Use the [remaining triples](../lifts396Z/README.md) in the order 198, 270, 330. For each geometry and each of its remaining triples, test one of the two moduli on the small parity, leaving the other unrestricted. This covers an even residue and bounds the zero contribution of an absent class. Since neither modulus is divisible by 3, charge the sum of its prices in both small regions. Keep 396 unrestricted even for `010`. No new compulsory lengths are counted.

The [tests](check.py) use the [marked-row comparison](../chain270Z/README.md#counting-the-rows-of-270) with one change to the destinations per file. All give strictly positive margins, excluding each violation. Either class could be deleted if redundant without changing the word, so each has a private point. Since each modulus is a multiple of 28, agreement with 28 would contradict this conclusion.

## Verification

The [first](replay.txt) and [second](confirm.txt) replays for the 142 files with 4,904 regional tests have minimum floors of 251494195 and 251494197 at scale $10^{15}$. The [audit](audit.txt) checks all 11,896 assignments on adding two parity choices to the 2,974 remaining assignments. A double violation belongs to both exclusions.

Use the [same inputs and helpers](../chain270Z/README.md#verification).

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2 --fast
python3 -Bu check.py "$NOTE25" "$UPDATE" 2 --signed
python3 -B audit.py
~~~
