# Four more orientations with 270 in the progression of 30

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0100100` and [geometry `555T`](../loss0100/README.md#geometry). Let $R_0,R_1$ be the original progressions modulo 6 of 30 and 42 respectively. Suppose 70 has no private point in $R_0$.

**The orientations `010`, `011`, `100` and `110` are impossible.** By [the preceding exclusions](../prefix270/README.md), this leaves only `101` under these assumptions.

## Proof

Use [the notation and conditions of the preceding comparisons](../prefix270/README.md#proof). For the four orientations here 270 must lie in $R_0$. Thus we are in case R, with 270 normalized to ninth zero of region 0. Keep 250 unrestricted. Let $s$ be the normalized quarter of 40, the first bit of the orientation. We use the [odd class at 88](../finish0103/README.md) and split on 112 as follows.

| $s$ | Case | Eighth of 112 | Quarter of 88 |
|---:|---|---|---|
| 0, 1 | S | Small parity or absent | Any |
| 0 | H0, H1 | 0, 1 respectively | Any |
| 0 | Q0, Q1, Q2 | 2 | 0, 1, 2 respectively |
| 1 | H1, H3 | 1, 3 respectively | Any |
| 1 | Q0, Q1, Q2, Q3 | 0 | 0, 1, 2, 3 respectively |

Indeed the sibling eighths of each quarter are interchangeable. In the half away from 40, its two quarters are also interchangeable. These binary permutations act in both large regions together and preserve all required halves and the quarter of 40. When $s=0$, a large 112 in the odd half can therefore use eighth 1. When it uses eighth 2, the odd quarters of 88 are interchangeable. When $s=1$, a large 112 in the even half can use eighth 0 and all four positions of 88 are allowed. The remaining large cases simply choose the first eighth of the given quarter.

Use exactly the [individual lengths and prices of the preceding proof](../prefix270/README.md#proof), adding one to $7b$ on the prescribed eighth of 112 in both large regions in each H or Q case. In each Q case also add one to $11c$ on the prescribed quarter of 88 in both large regions. The maximum $7b$ before the two targets on the common digit in region 1 is four. Region 0 uses no price of 70. The [overlap correction](../prefix270/README.md#overlap-in-r) applies only to `110`, with $d=40$. In the other three orientations the half of 60 does not contain the quarter of 40.

## Verification

The [verifier](check.py) uses 26 comparisons. The [audit](audit.txt) enumerates 256 placements of 112 and 88 over the four orientations, checks the binary permutations, and verifies 818,272 projected residues and 68,616 physical cells with multiplicity. There are 2,923 tests, with 647 omissions of 70 in region 0 and 776 grouped prices. The minimum normalized floor is 295098641 in units of $10^{-15}$ in both the [fast](fast.txt) and [signed](signed.txt) runs, for `110-Q3`. All floors are positive, contradicting the nonpositive comparison required for a cover.

Use the [external inputs](../choice389/README.md#replay), [ordinary evaluators](../more198Z/README.md#replay) and [optional grouped evaluator](../pairedFast/README.md). Omit `--paired` to use Python integers for the grouped prices. Run here with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" --paired | diff -u "$mode.txt" -
done
~~~
