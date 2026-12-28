# An odd class at 100 in 0100103

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and external estimates](../trim88/README.md#conditional-theorem). In word `0100103`, **100 must occur with an odd residue and a private point.** Its residue differs from the residue of 10 modulo 10. Together with the [exclusion of `0101103`](../quarters1103/README.md) this applies whenever 88 is absent or even.

## Proof

By the [preceding result](../force126/README.md), 126 occurs in the progression of 42. Keep its charge there. If 100 is absent or even, charge it across both small regions. Use the same [regional prices](../joint0003/README.md#the-binary-calculation) in case `J` only. In particular there is no compulsory length at 5 from 100, 150 or 250. The class at 66 pays in region 1, and 88 pays on the small parity. The [first replay](replay.txt) enumerates four regions for 150 and both parities for 250. The [second replay](confirm.txt) maximizes these charges after combining the weighted tests.

The [audit](audit.txt) covers all $2048\cdot4\cdot2=16384$ tuples. The 35 certificates contain 1,170 tests and 5,569 shape records. The minimum normalized margins in units of $10^{-15}$ are 83596348466 and 83596348467 in `J-LSX`. They are positive, so 100 must be present and odd. A redundant 100 could be removed without changing the word or frame. In particular 10 cannot contain the class at 100.

## Private points on the odd parity

Let $m$ be an admissible proper multiple of 100. Delete the classes at 10, 100 and $m$. For every odd class $A$ modulo 10, **the uncovered odd integers outside $A$ must occupy at least two residues modulo $m$**. Otherwise put 10 on $A$ and cover the single remaining odd residue by $m$, omitting $m$ if none remains. Any uncovered even integers belong to the old class at $m$. If it was present and even, put 100 over it. Otherwise omit 100. This keeps 10 odd and preserves the word and frame, contradicting the theorem.

In particular, when $m$ is absent or even, only the two different residues of 10 and 100 modulo 10 can contain uncovered odd integers. Taking either residue for $A$ shows that the private points of each of these two classes occupy at least two residues modulo $m$. For example, take $m=400$ if 400 is absent or even.

## Reproduction

Use the [two external directories](../choice389/README.md#replay). The first two commands accept `--fast` after the worker count for the optional [Note 25](../case375/README.md#replay) and [mixed](../loss0100/FAST.md) helpers respectively.

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py
~~~

After building both helpers and the [special price helper](../digit210/README.md#exact-checks), the [combined replay](../last378/reproduce.py) compares the archived outputs for 126, 100 and the [subsequent restrictions](../thirds0103/status.md). The word itself remains open.

~~~sh
python3 -B ../last378/reproduce.py "$NOTE25" "$UPDATE" --word 0100103 --parallel 4
~~~
