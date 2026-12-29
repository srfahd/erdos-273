# If the private points of 88 miss the progression of 42

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and estimates](../trim88/README.md#conditional-theorem) and word `0100000`. Write $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively. There is a [private point of 88](../col88/README.md) in $R_0$. Suppose **88 has no private point in $R_1$**.

Then 150 and 198 are in $R_0$ and 250 is odd. Moreover **108, 162 and 486 occur in the same small region, while 96 and 192 occur in the other small region**. The resulting four possibilities are `333D`, `333T`, `555D` and `555T`. All five classes just listed have even residues in original coordinates.

## Proof

Use [the 35 geometries](../loss0100/README.md#geometry) and the [regional deletion argument](../col88/README.md#regional-deletion), now omitting 88 in region 1 only. Indeed every point of that region is covered without 88, and region 0 retains its full charge. The argument for mixed orders applies verbatim, including the 115 of the 2,010 tests in region 1 with 88 before another label. No length at 5 uses 88.

Use the odd residues at [100](../odd100Z/README.md) and [150](../odd150Z/README.md), leaving the progression of 150 open. The private point of 150 rules out the third odd progression. This calculation does not need the [stronger location theorem](../loc150Z/README.md). Let $y$ denote the region of 150, $z$ the parity of 250 and $t$ the region of 198. Here 0 denotes the large parity when used for $z$. Missing classes at 250 and 198 can be given small destinations. Use the same [binary calculation](../joint0003/README.md#the-binary-calculation) with the following restrictions.

| File prefix | $y$ | $z$ | $t$ | Additional lengths at 5 |
|---|---|---|---|---|
| `N` | 1 | Either | Any | None |
| `C` | 0 | 3 | Any | 100, 150 |
| `F1` | 0 | 0 | 1 | 100, 150, 250 |
| `F35` | 0 | 0 | 3 or 5 | 100, 150, 250 |
| `F0` | 0 | 0 | 0 | 100, 150, 250 |

The first four comparisons work on all 35 geometries. The last works on 31. The [integer replay](replay.txt) enumerates allowed placements for the restricted labels. The [rational replay](confirm.txt) maximizes their combined test charges. Both give a minimum normalized lower bound of 414809568 in units of $10^{-15}$ in `F0-335T`. Thus all 171 comparisons contradict the necessary nonpositive margin.

The [audit](audit.txt) covers 32,764 of the $2048\cdot2\cdot2\cdot4=32768$ assignments exactly once. The only remaining tuples, in the order $108,162,486,96,192,256,150,250,198$, have the form

$$
(x,x,x,8-x,8-x,p,0,0,0),\qquad x\in\lbrace3,5\rbrace,\quad p\in\lbrace0,3\rbrace .
$$

These four tuples are necessary conditions. No cover is known to realize one.

## Presence and private points

Each of the five small labels must be present. Otherwise insert the missing class in region 0. This preserves the frame and the word and cannot create a private point of 88 in $R_1$. Its new destination contradicts the list of remaining tuples. The same reasoning allows any class entirely outside the free grid to be deleted first. These five classes and the class at 198 all have private points. Removing any one of them if redundant would preserve the hypothesis on $R_1$, since none meets $R_1$. Thus, for example, 192 differs from 96 modulo 96, 486 differs from 162 modulo 162, and 198 differs from 66 modulo 66.

For 250 the same conclusion about a private point requires care. Its absence is impossible, but its deletion could turn a point of 88 in $R_1$ into a private point. The proved alternative is that 250 has a private point or that some integer in $R_1$ is covered precisely by 250 and 88.

## Verification

Run the following commands here with the [external inputs](../choice389/README.md#replay). Compare the first two outputs to the archived transcripts before auditing. The [two accelerators](../col88/README.md#reproduction) are optional and selected by a final `--fast`.

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py
~~~
