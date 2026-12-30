# Local grids for all fourteen pairs allowed by the quarter bounds in orientation 111

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Scope

Use `0100100`, geometry `555T`, orientation `111`, with 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42. Impose the [quarter bounds](../closeCross/README.md) and [the witness in the quarter of 40](../locate270T/quarter.md). Thus

```math
|A|\ge 3,\qquad |B|\ge 2,\qquad \max(|A|,|B|)=4,\qquad 1\in A.
```

**All fourteen pairs allowed by these conditions occur in the local grid model below.** The simultaneous interchange of quarters 0 and 2 gives ten representatives. All seventeen labels in the model have private grid points, including the main [reserve classes](../sixReserves/README.md).

The [two grid tests](../liftR1/README.md#two-tests-on-the-same-grid) are used exactly. As in [the earlier local example](../local023/README.md), we prescribe the sets $V$ directly. We do not construct the other moduli that would have to leave precisely these sets on all fibres simultaneously. The example does not model all reserve classes, enforce the global weighted comparisons or produce an integer cover.

## One assignment of positions

Write $(x,y)$ for residues modulo 25 and 7. A row specifies $x$ modulo 5, a lift specifies $x$ modulo 25, a column specifies $y$ and a cell specifies a row and a column. Write $e=0,\ldots,7$ for the binary eighth, $q=e\bmod 4$ for the quarter and $j=0,1,2$ for the ternary third in each region. In transformed coordinates these addresses are $2e$ modulo 16 and $z+3j$ modulo 9 for region $z$. Each entry below gives one residue class on its support.

| Label | Grid position | Support |
| --- | --- | --- |
| 10 | Row 0 | Both regions |
| 28 | Column 0 | Even quarters |
| 30 | Row 1 | Region 0 |
| 40 | Row 3 | Quarter 1 |
| 42 | Column 1 | Region 1 |
| 60 | Row 2 | Odd quarters of region 0 |
| 70 | Cell $(4,2)$ | Both regions |
| 100 | Lift 4 | Odd quarters |
| 126 | Column 4 | Third 0 of region 1 |
| 150 | Lift 9 | Region 0 |
| 210 | Cell $(4,3)$ | Region 1 |
| 240 | Row 1 | Eighth 1 of region 1 |
| 280 | Cell $(4,6)$ | Quarter 2 |
| 400 | Lift 19 | Eighth 1 |
| 420 | Cell $(4,5)$ | Odd quarters of region 1 |
| 600 | Lift 14 | Quarter 1 of region 0 |
| 1200 | Lift 24 | Eighth 5 of region 0 |

## Choosing the uncovered pairs

On each fibre start with the union of all active positions in the table. In region 0 on a quarter outside $A$, form this union without 150. In region 1 on a quarter outside $B$, form it without 210. This defines $V$. Both labels still count in the tests wherever active. On each fibre all active positions except the one omitted from the union have private pairs in $V$.

With $r,t,l,k$ active rows, columns, lifts and cells respectively, delete $r$ rows, $t$ columns and $l-1+z$ lifts. Minimize the number $N$ of surviving cells. These largest allowed choices suffice by monotonicity. The witness threshold is $k+1-z$. The [enumeration](model.py) checks every choice in all eight eighths and three thirds of both regions. The minima and thresholds coincide throughout each quarter for a given omission choice.

| Region | Thresholds in quarter order | Minima with full union | Minima with omission |
| --- | --- | --- | --- |
| 0 | 2, 2, 3, 2 | 6, 7, 6, 7 | 1, unused, 2, 1 |
| 1 | 2, 3, 3, 3 | 2, 3, 3, 3 | 1, 2, 2, 2 |

Thus each local test passes precisely on its assigned quarters.

## Projection modulo 1200

The same models also meet the [two reassignment inequalities](../locate270T/quarter.md#a-test-for-reassignment-modulo-1200) on their local projections. Keep the chosen $V$ fixed and remove the four labels 240, 400, 600 and 1200. Put $(e,z,x)$ in $E$ if for some $j,y$ the point $(x,y)$ belongs to $V$ and none of the other thirteen labels covers it. In normalized coordinates the three entries specify residues $2e,z,x$ modulo 16, 3 and 25 respectively. They distinguish 400 possible positions in the two regions.

All fourteen projections give the same ten exposed residues. Over all choices of a class at 400 and a class at $d$, the minimum number of exposed residues left outside their union is three for $d=240$ and six for $d=600$. The check includes every residue class at each modulus, including those with empty intersection with $E$. This only tests the projection on these two regions.

The [transcript](model.txt) lists the ten representatives and the exposed residues. Run with assertions enabled in this directory.

~~~sh
python3 -B model.py | diff -u model.txt -
~~~
