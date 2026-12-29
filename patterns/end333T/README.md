# Exclusion of geometry 333T for 0101100

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem). **A covering cannot combine word `0101100` with geometry `333T`.**

## Exhaustion

By [the orientation and location comparisons](../aheadWide/README.md) only orientation `111` with 250 on the large parity, 126 and 198 in region 1 and 270 in region 0 remains. Use the [seven positions of 112 and 88](../finish555D/README.md#the-last-seven-comparisons) as a partition. In `333T`, [the small parity and absence of 112](../expand333T/README.md#conditional-theorem) and [the entire branch Q0](../octQ0/README.md) have already been excluded. The latter proof includes every position of 336, even when 352 lies on sixteenth 4.

Let $q$ denote the binary eighth in a large region. The remaining cases are as follows.

| Case | Eighth of 112 | Quarter of 88 | Additional split at 352 |
|---|---:|---|---|
| H1 | 1 | Any | None |
| H3 | 3 | Any | None |
| Q1 | 0 | 1 | None |
| Q3 | 0 | 3 | None |
| Q2S | 0 | 2 | Small parity or absent |
| Q20 to Q24 | 0 | 2 | Representative sixteenth 0 through 4 |

In Q2 the normalization of 352 uses exactly [the six orbits in Q0](../octQ0/README.md#physical-data). In particular, exchanging the two eighths in quarter 2 preserves the quarter of 88. This exchange is permitted even when 88 lies in that quarter. The same binary permutation must be used in both regions since none of 88, 112 and 352 is divisible by 3. In H1 and H3 the quarter of 88 is free on the large parity. We discard its physical discount there.

## Local comparison

Use the [single-eighth tests](../octQ0/README.md#tests-at-depth-four) and the same compulsory length at 5 as in Q0. Write $I$ for the indicator of the specified sixteenth of 352 and $K$ for that of the specified quarter of 88, using zero whenever no position is marked. Let $u$ be the eighth of 112. With $z$ the large region and $j$ its ternary ninth, the remaining two individual lengths before the common digit satisfy

```math
7b=[q\text{ even}]+[q=u]+z(1+[3\mid j]),\qquad 11c=1+z+K+I.
```

In particular $7b+1+z\le6$. For both large regions use [the common digit of 70 and 210](../unionPortfolio/README.md) and the same enlarged event as in Q0. The comparison uses the [Q0 address restrictions](../octQ0/README.md#physical-data) with exactly the changes to 112, 88 and 352 in the table. The other addresses, including those of 180, 330, 336, 378, 396 and 420, are unrestricted.

## Verification

The [verifier](check.py) uses 1,497 regional tests, 443 of them grouped. The [audit](audit.txt) enumerates 2,048 nominal triples of residues at 112, 88 and 352 modulo 16, 8 and 32 respectively, with 88 on the large parity. It checks all prefix permutations, 314,720 projections and 32,850 physical entries. It also checks the compressed bounds against individual cells. The ten [fast](fast.txt) and [signed](signed.txt) comparisons each have positive base floor. Their minimum in both modes is **116621272** in units of $10^{-15}$, at Q22. Each contradicts the nonpositive comparison required for a cover. This exhausts the positions and proves the theorem.

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay). In this directory run with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
