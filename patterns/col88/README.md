# A private point of 88 in the progression of 30

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and external estimates](../trim88/README.md#conditional-theorem) and word `0100000`. In original coordinates let $R_0,R_1$ be the progressions modulo 6 of 30 and 42 respectively.

**The class at 88 has a private point in $R_0$.** In particular the residues at 22, 66 and 88 are pairwise distinct modulo 22. Indeed, the [private points of 66](../force66/README.md) and [88](../finish0103/README.md) already separate them from 22. If 66 and 88 agreed modulo 22, every point of 88 in $R_0$ would belong to 66, since 66 is in $R_0$ and $\operatorname{lcm}(6,22)=66$.

## Regional deletion

Suppose no point of 88 in $R_0$ is private. Every point in this progression must then be covered by a class other than 88. In the [whole-region comparison](../joint0003/README.md#the-binary-calculation) remove the charge of 88 in region 0 only. Retain the full charge in region 1. This uses the hypothesis separately on the tested progression. No global deletion of a residue class is needed.

The stored mixed orders still list all 517 labels. In 30 of the 1,270 tests on region 0, the entry for 88 precedes another label. Fix the test, the ranks and their discounts. The [rank-zero argument](../loss0100/README.md#constant-term-at-rank-zero) makes the modified mixed cost $G-HC$ increasing and supermodular on arbitrary sublists, since every discount used here satisfies $0\le H\le\alpha_0$. At an entry $m\ne88$ write $A$ for its full prefix and $B=A\setminus\lbrace88\rbrace$. With $U=G-HC$,

```math
 U(B\cup\lbrace m\rbrace)-U(B)\le U(A\cup\lbrace m\rbrace)-U(A).
```

Thus the full-order increments for the other labels still give upper bounds when 88 is absent locally. This argument applies before averaging and rounding. The [integer replay](replay.txt) sets the price of label 88 in region 0 to zero after computing all increments. The [rational replay](confirm.txt) omits this region when summing the charge of 88. No compulsory length at 5 uses 88.

## Exhaustion

By [the parity restriction at 100](../odd100Z/README.md), 100 occurs on the original odd parity. In the transformed coordinates its label is therefore charged on both large regions. The label 126 remains unrestricted. In each of the [35 geometries](../loss0100/README.md#geometry), denote the region of 150 by $y$, the parity of 250 by $z$ (0 large, 3 small), and the region of 198 by $t$. Missing labels can be put in small regions nominally. A compulsory length is used only for a class that is present.

| Prefix | $y$ | $z$ | Additional compulsory lengths at 5 |
|---|---|---|---|
| `J` | Any | Any | None |
| `N` | 1, 3 or 5 | Any | None |
| `C` | 0 | 3 | 150 and 100 |
| `F` | 0 | 0 | 150, 100 and 250 |

Digits following `F` specify the permitted values of $t$. With no digits, all four values are permitted. These restrictions apply **after** summing prices with the test weights.

* The geometries `00` and `01` use `J` alone. All others use `N` and `C`.
* For $y=z=0$, the geometries `0S` and `551B` use `F`. The eleven other geometries ending in `B` or `O` use `F035` and `F1`.
* The four geometries `333D`, `333T`, `555D` and `555T` use [binary quarters](../quarter0000/README.md) for $y=z=0$. Each of the remaining sixteen geometries uses `F0`, `F1` and `F35`.

The [index audit](audit.txt) covers $2048\cdot4\cdot2\cdot4=65536$ assignments exactly once. The 140 whole-region files cover 65,520 of them. They contain 7,043 regional tests and 15,591 shape records. The integer calculation uses 667 comparisons. The two minimum normalized lower bounds, rounded down in units of $10^{-15}$, are 2,055,203,353 and 2,055,203,355, both in `F35-10`. The twelve quarter files cover the last sixteen assignments and also have strictly positive margins. A cover would require a nonpositive comparison, proving the theorem.

## Reproduction

Use the [external inputs](../choice389/README.md#replay). From this directory run

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py
~~~

Compare the price calculations to the archived transcripts before auditing. Append `--fast` to the first two commands for the optional [Note 25](../case375/README.md#replay) and [mixed](../loss0100/FAST.md) helpers respectively. The audit checks the joint index partition and the regional transcripts. Run both [quarter verifiers](../quarter0000/README.md) separately to establish the remaining price comparisons.
