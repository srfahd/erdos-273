# Why the two grid tests alone allow 023

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Local statement

In both orientations `101` and `111` the [two grid tests](../liftR1/README.md#two-tests-on-the-same-grid) admit the local masks $A=\lbrace 0,2,3\rbrace$ and $B=\lbrace 0,1,2,3\rbrace$, even with private grid points for 40 in quarter 1 of both regions. Thus these tests and that privacy condition alone do not force a first witness in the quarter of 40.

## Construction

On the grid $(\mathbb Z/25)\times(\mathbb Z/7)$ write a point as $(x,y)$. Start with the following positions, with $h$ the middle orientation bit and $q$ the quarter.

| Type | Labels and digits | Active support |
|---|---|---|
| Rows $x\bmod 5$ | 10 at 0, 30 at 1 | 10 throughout, 30 in $R_0$ |
| Rows $x\bmod 5$ | 60 at 2, 40 at 3 | 60 in $R_0$ for $q\bmod 2=h$, 40 in quarter 1 of both regions |
| Columns $y$ | 28 at 0, 42 at 1, 126 at 4 | 28 on even quarters, 42 in $R_1$, 126 in the first third of $R_1$ |
| Lifts $x$ | 100 at 3, 150 at 9 | 100 on odd quarters, 150 in $R_0$ |
| Cells $(x\bmod 5,y)$ | 70 at $(4,2)$, 210 at $(4,3)$ | 70 throughout, 210 in $R_1$ |

In a second model also put 600 on lift 8 in quarter 0 of $R_0$, 280 on cell $(4,6)$ in quarter 2 of both regions, and 420 on cell $(4,5)$ in the odd quarters of $R_1$.

In both models, on each fibre take $V$ to be the union of the indicated active positions. A private grid point belongs to just one of these positions. Every active position has such a point except 100 in quarter 1, where 40 contains its entire lift. In particular removing 100 in that quarter leaves only one cell needed in $R_0$, so the first test fails there.

The [enumeration](check.py) minimizes $N(S,T,P)$ over the allowed numbers of rows, columns and lifts. It suffices to fill each allowance since adding a choice cannot increase $N$. The table lists the minima and thresholds in quarter order $0,1,2,3$. Both choices of orientation give the same numbers, whether 126 is active or inactive in $R_1$.

| Model | Region | Minimum $N$ | Threshold | Witnesses |
|---|---|---|---|---|
| Initial | $R_0$ | 6, 1, 6, 7 | 2, 2, 2, 2 | `023` |
| Initial | $R_1$ | 2, 2, 2, 2 | 2, 2, 2, 2 | `0123` |
| With 600, 280, 420 | $R_0$ | 6, 1, 6, 7 | 2, 2, 3, 2 | `023` |
| With 600, 280, 420 | $R_1$ | 2, 3, 3, 3 | 2, 3, 3, 3 | `0123` |

## Scope and verification

The initial model leaves 600, 280 and 420 inactive. The second includes them on the stated supports. Both models prescribe $V$ directly. Neither constructs the remaining labels that would have to realize these sets simultaneously in a cover, checks the global weighted comparisons or establishes existence of such a cover.

Reproduce the [counts](check.txt) with assertions enabled.

~~~sh
python3 -B check.py | diff -u check.txt -
~~~
