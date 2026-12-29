# Private points of 88 in both large progressions

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and estimates](../trim88/README.md#conditional-theorem) and word `0100000`. In original coordinates let $R_0,R_1$ be the progressions of 30 and 42 modulo 6 respectively. **The class at 88 has a private point in each of $R_0$ and $R_1$.** In particular its private points meet both progressions modulo 264 within that class that are outside the class at 6.

## The last four geometries

The [regional deletion argument](../col88/README.md) already gives a private point in $R_0$. Suppose there is none in $R_1$. The [first reduction](../second88/README.md) puts 150 and 198 in region 0 and 100 and 250 on the large parity. It leaves four geometries, `333D`, `333T`, `555D` and `555T`. Impose all [twelve necessary locations](../expand88/README.md) on each, allowing both regions 0 and 1 for 180. This gives eight assignments. No restriction is needed on 270.

Keep the full charge of 88 in region 0 and omit its charge in region 1, just as in the two preceding reductions. The [argument for mixed orders](../col88/README.md#regional-deletion) also applies in the nine of the 150 tests in region 1 where 88 precedes another label.

## The length at 750

The [rules](rules.py) now distinguish the region of 750. The suffixes `0` and `1` put 750 in the indicated large region. The suffix `35` permits either small region and covers absence by a nominal choice. There is one class at most at this modulus. Since $750=6\cdot125$, in a large region containing the class it imposes a restriction of length $1/125$ at 5 on **every** binary quarter and ternary row. Keep 750 in the mixed list and charge its combined price at the permitted destination. No length is required in the small case.

At a large region $z$ let $e_z$ be 1 for the suffix specifying that region and 0 otherwise. In the [binary calculation](../joint0003/README.md#the-binary-calculation) for branch `F`, normalize the quarter of 40 to zero. Write $h,p$ for the halves of 60 and 100. In units of $1/1000$, the following are lower bounds for the sum of singleton lengths in quarter $q$.

```math
 b=200(2-z)+40[z=0]+8+8e_z,\qquad
 n_q=b+200[q=0]+200[z=0][q\bmod 2=h]+40[q\bmod 2=p].
```

The two contributions of 8 come from 250 and, when present in $z$, 750. The comparison counts lengths with multiplicity and uses no disjointness. For cap $d/1000$ put

```math
 H(n)=\frac{(\min(800,n)-d)_+}{1000-d},\qquad
 L=H(b),\qquad D=2\min_{h,p}\frac14\sum_{q=0}^3H(n_q)-L.
```

Each quarter has discount at least $L$. Taking $h=p=0$ in the minimum leaves two quarters at $L$, so $L\le D\le H(800)$. Thus the same binary rank bound applies with $D$ at rank one and $L$ at higher ranks. No other prices or high estimates change except through these discounts and the location restrictions.

## Exact verification

The [integer calculation](replay.txt) enumerates both regions of 180 and the permitted regions of 750. The [rational calculation](confirm.txt) maximizes their combined test charges independently. The [audit](audit.txt) covers all $8\cdot4=32$ assignments exactly once, and checks the lower bounds on the sum and minimum of the quarter discounts for 801 caps, two large regions, three suffixes and sixteen orientations of 40, 60 and 100.

The twelve files contain 990 regional tests and 1,168 shape records. The minimum normalized lower bounds, rounded down in units of $10^{-15}$, are 218,080,808 and 218,080,809, both in `555D-0`. A cover requires a nonpositive comparison. This contradiction proves the assertion for $R_1$. The statement modulo 264 follows from $\operatorname{lcm}(6,88)=264$ and the odd parity of 88.

## Reproduction

Use the [external inputs](../choice389/README.md#replay). From this directory run

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE"
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py
~~~

Compare the price calculations with the archived transcripts before auditing. The first two commands accept a final `--fast` for the [optional helpers](../col88/README.md#reproduction).

## Scope of the comparison

The twelve vectors use the assumption on 88. To measure its effect, restore its full charge in region 1 while leaving every other restriction and every weight fixed. This is a diagnostic on the same restricted placements. Those placements were derived under the contrary hypothesis and are not imposed on a general cover.

For a vector with weight sum $V$ and integer price scale $S$, let $D$ be the sum of the weighted integer charges of 88 on region 1. Its charge on region 0 stays unchanged. If $M$ is the normalized floor in [the rational replay](confirm.txt), the new floor lies between

$$
M-\left\lceil\frac{10^{15}D}{SV}\right\rceil
\quad\text{and}\quad
M-\left\lfloor\frac{10^{15}D}{SV}\right\rfloor .
$$

Indeed the old scaled value differs from $M$ by a number in $[0,1)$. The [recalculation](restored.txt) gives twelve negative upper endpoints, the largest being $-674583410870$. The fixed vectors cannot be used unchanged to exclude the word. This test makes no assertion about other choices of weights.

~~~sh
python3 -Bu restore.py
~~~

Append `--fast` to use the optional mixed accelerator.
