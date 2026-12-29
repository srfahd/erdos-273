# Placing 540 in the progression of 30

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In `333T-1010Y` suppose 180 is in region 0, the progression of 30, and 280 has the common digit $G$ of 70 and 210 modulo 5. Then **540 has a private point in region 0**.

## The small parity

Use [the placement of 240 and the large parity at 400](../last240T/README.md), [420 in region 1](../locate420T/README.md), [280 in the half of 28](../locate280T/README.md) and [the joint calculation on G](../child280T/README.md#verification). Use the transformed coordinates $x=2q$ with 112 at octant 0, 40 at quarter 1 and 240 at octant 3. The interchange of octants 3 and 7 preserves the tested quarters and the set of octants at 400. Mark 750 throughout region 0 and 400 in each of its eight octants in turn, in both large regions. Use the same single addresses when maximizing each total low charge. In all comparisons here the joint price of 70 and 280 in region 0 has weight $4/6$ on the deeper kernel for tests contained in the odd half. There 280 has no compatible charge. In the other tests use $1/6$ unless specified otherwise.

In S suppose 540 is absent or on the small parity. Charge it at the most expensive odd residue modulo $\gcd(540,24)=12$. Leave 810 unrestricted. Take the four even octants at 336 by maximizing each coefficient separately after sorting, as in [the calculation at 420](../locate420T/README.md). These comparisons exclude S.

## The progression of 42

If 540 lies in region 1, the [comparison on 27 bands](../bands810T/README.md) forces 540 to have odd $q$ and 810 to lie in region 0. Hence for 540 we use $x=10\bmod12$ and for 810 we use $x=0\bmod6$. Add 200 in units of $1/1000$ to the physical length at 5 on the chosen ninth of 540 in the odd half of region 1. In the mixed discount of that region the other lengths at 5 are independent of the ninth, so place it at zero. For the high and pure bounds sort separately for every choice of ninths at 378 and 540 and even octant at 336. Use the [maximum over the sorted matrices](../odd180T/README.md#the-physical-calculation). These comparisons allow all $9\cdot9\cdot4$ relations to the third of 126, including coincidences.

Write $Y$ for the ninth of 270 and $T$ for the third of 180 in region 0. The class of $810=2\cdot81\cdot5$ acts on three rows, one twenty-seventh of that region, in every octant. The following two comparisons exhaust the possibilities.

* **R.** If the digit of 810 is $G$ and its rows lie outside $Y$, omit both 70 and 280 on these three extra rows in whole-region and even-half or even-quarter tests. Thus they use at most 69 rows, leaving 42 of the outer 54. Give the joint deeper kernel weight $12/54=4/18$ by the [outer strip argument](../odd180T/end.md#the-ninth-of-270). The odd-half and odd-quarter tests keep the original omission of $T$ and $Y$, so the three rows may intersect $T$. No overlap credit is taken.
* **C.** In any other case use a credit on the rows occupied by 810. On each even octant the digits of 10, 30 and 60 are active. On each of octants 1, 3 and 5 use the same three digits, with 40 or 240 in place of 60. If 810 has one of these digits, it repeats a whole digit. If it has the fifth digit $F$, it covers the child of 150 and, in the indicated odd octants, also the distinct child of 100. If it has digit $G$ on $Y$, it repeats 270. Hence in every case the overlap is at least 40 on the four even octants and 80 on the three indicated odd octants.

Including 810, the nominal lengths at 5 on these cells are at least 856 and 896 respectively. Thus the [truncated overlap estimate](../t355/joint.md#recovering-the-overlap-at-5) allows these credits. For a test with octant set $J$ and cap $i/1000$, divide the sum of indicated credits over $J$ by $27\lvert J\rvert(1000-i)$ for the extra demand per unit area. We use 810 to establish the savings, leaving its extra length out of the upper bounds for the mixed discount and the high and pure prices. This uses the weaker nominal sums as in [the octant credit](../odd180T/three.md#the-remaining-digits). Those sums are at most 936. Omission of 70 and 280 on $Y$ remains valid since the supporting measure excludes the whole digit of 270 there.

The positive bounds exclude region 1. Deleting a redundant 540 would preserve the hypotheses and allow S, proving the private-point assertion.

## Verification

The [verifier](verify.py) prints the method, parity string at 112, 352 and 448, octant at 400, test and double-event counts and normalized margin multiplied by $10^{15}$ and rounded down. Octants 5, 6 and 7 reuse the files for 1, 2 and 3. All eight addresses are recalculated.

| Group | Files | Comparisons | Tests | Double events | Minimum |
|---|---:|---:|---:|---:|---:|
| [S](S/replay.txt) | 20 | 32 | 2,678 | 1,145 | 3,313,396,951 |
| [R and C](R/replay.txt) | 40 | 64 | 5,269 | 1,885 | 16,755,378,831 |

Use the [two external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` select the integer accelerators. Use `--cross` with these flags for an independent calculation of the virtual prices in Python.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE" S
python3 -Bu verify.py "$NOTE25" "$UPDATE" R
~~~
