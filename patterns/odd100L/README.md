# The parity of 100 in 0101100

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem). In word `0101100`, **100 occurs with an odd residue and has a private point**. In particular its digit modulo 5 differs from that of 10.

## Proof

Let $R_0,R_1$ be the original progressions modulo 6 containing the classes at 30 and 42, respectively. In this word both 60 and 66 lie in $R_1$. In transformed coordinates charge 10, 22, 28, 40, 70 and 88 on the two large regions, 30 on region 0, and 42, 60 and 66 on region 1.

Suppose 100 is absent or even. Charge it on both small regions, which also bounds the zero contribution of an absent label. Use all [35 geometries](../loss0100/README.md#geometry) on the six coordinates 108, 162, 486, 96, 192 and 256. Leave 126, 150, 198, 210, 250, 270, 330 and 396 unrestricted. In particular no placement result from `0100000` is used.

Apply the [whole-region comparison with 60 in region 1](../even66/README.md#proof-of-exclusion). Only 10, 30, 40 and 60 contribute compulsory lengths to the discount at 5. For a cap $d/1000$ put $H_j=(200j-d)_+/(1000-d)$. In region 0 the counts in the binary quarters are 2, 2, 2 and 3 up to permutation. In region 1 they are either 1, 1, 2 and 3 or 1, 2, 2 and 2. Thus the inner discounts in regions 0 and 1 are $H_2$ and $H_1$, respectively, and the discounts at binary rank one are

$$
(H_2+H_3)/2,\qquad (3H_2-H_1)/2.
$$

These bounds apply in every retained row of the large regions. The [comparison of binary ranks](../loss0100/README.md#sorting-the-discount) justifies the second expression in either orientation.

The [integer replay](replay.txt) enumerates the distinct remaining restrictions within each geometry. The [rational replay](confirm.txt) maximizes the combined charges over each allowed set of destinations. The [audit](audit.txt) checks all 2,048 nominal assignments and compares the transcripts. The 35 files contain 1,086 tests. Both calculations give the same minimum normalized margin rounded down at scale $10^{15}$, namely 1150010288 in `331T`. This contradicts the nonpositive comparison required for a cover.

Deleting a redundant class at 100 preserves the word and frame and would give the excluded case of absence. Thus 100 has a private point. Agreement modulo 5 with 10 would put the entire odd class at 100 inside 10.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and run in this directory. The first two commands also accept a final `--fast` with the [optional accelerators](../col88/README.md#reproduction).

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py
~~~
