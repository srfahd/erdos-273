# Eliminating an even residue at 28 in the 50 exceptions

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the earlier parity result](../class28/README.md), the [combined high comparison](../high389/README.md) and their external estimates. Suppose a finite covering by single residue classes at distinct moduli $m=p-1$, with $p\ge5$ prime, has

```math
(a_4,a_6,a_{12},a_{16},a_{18})=(0,1,2,2,0),\qquad a_{10}\equiv1\pmod2.
```

Write $(a,b)=(a_{36},a_{72})$ in standard ranges, inserting zero if missing. Assume $a$ differs from 6 and 30 and is either even or congruent to 1 modulo 6. Then **both 28 and 40 must occur with odd residues and private points, for every $b$**.

Indeed, [class40](../class40/README.md) gives the result for 40 and a private point for 28. For 28, [class28](../class28/README.md) leaves 50 possible exceptions. In each, either $b$ is 6 or 30, or else

```math
 a\equiv10\pmod{12},\quad b\equiv22\pmod{24},\quad a\not\equiv b\pmod9.
```

We exclude an even residue at 28 in these 50 pairs. This still leaves the possibility of both residues odd at $(10,6)$.

## Four placement cases

Suppose 28 has an even residue. Use [the reduction for the 50 pairs](../even28/README.md), with representative $(10,6)$ and path `01010`. Remove the classes at 4, 6, 12, 16, 18, 36 and 72. In the transformed coordinates put $z=3(x\bmod2)+(x\bmod3)$. The transformed residue at 28 is odd, 10 and 22 are even, 40 is at 0 modulo 8, 30 and 60 belong to region 0, and 42 and 66 to region 1. Both regions 0 and 1 are full. [The next reduction](../trim96/README.md) forces 96 and 108 into regions 3 or 5. There are four choices for this pair of regions. We impose no additional restrictions at 70 or 88.

Work on the grid modulo $864=32\cdot27$. Row indices are residues modulo 27 and columns are residues modulo 32. In region 3 the six selected nonempty rows have widths $(6,6,6,2,2,2)$, and in region 5 the six widths are all 6. These follow from the initial widths $(3,1,0)$ and $(3,3,0)$ modulo 9 on the 144-grid by tripling the rows and doubling the columns.

* In the region of 96 remove one column per row. The placement can hit at most one since $32\mid96$. Keep exactly the reduced widths by discarding extra positions if necessary.
* In the region of 108 discard one row of greatest width from the list of widths. The placement can hit only one row since $27\mid108$. If it hits a narrower row, discard that row and trim a widest one to the narrower width. If it misses, discard any widest row.

Regions 0 and 1 are unchanged. No remaining point is charged to 96 or 108. In the [checker](check.py) the keys are representative transformed residues at 96 and 108 giving exactly the required widths. They need only represent these widths and the pure upper prices proved below.

| Key | Widths in region 3 | Widths in region 5 | Tests | Normalized margin times $10^{15}$ rounded down |
|---|---|---|---:|---:|
| `27_3` | 5, 5, 1, 1, 1 | 6, 6, 6, 6, 6, 6 | 49 | 55,235,491,967 |
| `27_23` | 5, 5, 5, 1, 1, 1 | 6, 6, 6, 6, 6 | 72 | 12,081,901,301 |
| `11_3` | 6, 6, 2, 2, 2 | 5, 5, 5, 5, 5, 5 | 145 | 1,032,684,915 |
| `11_23` | 6, 6, 6, 2, 2, 2 | 5, 5, 5, 5, 5 | 63 | 44,787,423,999 |

## Prices after removal

Let $W$ be the list of positive widths of any test. For a remaining pure label $m$, put $d=\gcd(m,864)$. Among the 31 remaining pure labels with $m\le10^6$, every $d$ is divisible by 27 or by 32. A class fixing its residue modulo 27 meets only one row. A class fixing its residue modulo 32 meets at most one position per row. Put $B(W,d)=\max W$ if $27\mid d$ and $B(W,d)=|W|$ otherwise, where $|W|$ counts the rows. The multiplicity of a residue modulo $d$ is at most

```math
 C(W,d)=\min(864/d,B(W,d)).
```

Divide by $\operatorname{lcm}(m,864)$ for an upper bound on the mass by the Chinese remainder theorem. The [geometric check](lift.py) verifies this bound equals the greatest multiplicity price of the representative before rounding, for every remaining pure label in every test. In particular these prices apply no matter which columns the actual cuts have left.

Use the [weighted comparisons](../quarter389/README.md#tests-and-low-prices) with all four quarters in regions 0 and 1, as in [the removal of 96](../trim96/README.md). These regions have nine rows, each of width 16 for a whole test, 8 in a half and 4 in a quarter. Regions 3 and 5 are tested only whole. Their mixed prices depend only on the sorted widths. Use the same [binary increments for the combined high comparison](../even28/README.md#ruling-out-01011-by-quarters). To price the two smaller regions, refine the last binary rank into exact rank 4 and ranks at least 5, and the last ternary rank into exact rank 2 and ranks at least 3. Use the **maximum** occupied fraction over the refined rectangles of each coarse cell. In particular a row of width $1/32$ contributes differently at the two binary ranks. The maximum bounds the weighted high charge without requiring independence from these refined ranks.

The [four certificates](cert.json.gz) use 329 weighted tests and give the strictly positive margins in the table for all placements, contradicting coverage. The [transfer check](lift.py) enumerates all $50\cdot48\cdot54=129{,}600$ choices of exceptional pair and original even residues at 96 and 108. It selects two original even regions once per pair before those placements. Regions 3 and 5 correspond to original ternary digits 0 and 1 for 44 pairs and 1 and 0 for 6 pairs. It checks row selection and all pure bounds on the retained positions in each region. The original odd part remains intact for all binary subdivisions. This proves the theorem.

## Replay

Set NOTE25 and UPDATE as in [the setup](../choice389/README.md#replay). After checking [the preceding reduction](../trim96/README.md#replay), run from this directory

~~~sh
python3 -B lift.py
python3 -Bu check.py "$NOTE25" "$UPDATE" --fast
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
~~~

Compare [lift.txt](lift.txt), [replay.txt](replay.txt) and [confirm.txt](confirm.txt). Omit `--fast` for the Python low prices. The [second calculation](confirm.py) works directly from the four width lists and the pure multiplicity formula, using the independent rational rank kernel.

The optional [search](../quarter389/search.py) uses the [priorities dependencies](../priorities/README.md#replay). The first proposal, `27_3`, used pre-removal pure maxima. The other three used the reduced maxima and initial test orders from [the six preceding certificates](../trim96/cert.json.gz). Both exact replays use the bounds after removal for all four proposals.

~~~sh
for key in 27_3 27_23 11_3 11_23
do
  python3 -Bu ../quarter389/search.py "$NOTE25" "$UPDATE" "/tmp/trim108-$key.gz" 0 trim108 "$key"
done
~~~
