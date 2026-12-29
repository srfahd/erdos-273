# Four possible triples in 0100000

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and estimates](../trim88/README.md#conditional-theorem) and word `0100000`. Write $R_0,R_1$ for the progressions modulo 6 containing the classes at 30 and 42, respectively. By [the location results](../frontier0000/README.md) each of 198, 270 and 330 is present and lies in one of these two progressions.

**If 330 is in $R_1$, then 198 is in $R_1$. If 198 is in $R_1$, then 270 is in $R_0$.** Thus, in the order 198, 270, 330, the only possible triples are `000`, `010`, `100` and `101`.

Take the [35 geometries](../loss0100/README.md#geometry) on the six coordinates $108,162,486,96,192,256$. With the locations of 126 and 210 already fixed in $R_1$, the 16,384 nominal assignments from the three additional binary choices reduce as follows.

| Triple | Assignments remaining |
|---|---:|
| `000` | 1,640 |
| `010` | 734 |
| `100` | 331 |
| `101` | 600 |
| Other | 0 |

## Counting the rows of 270

Use the [transformed coordinates](../routes389/README.md#proof) with the full price of 88 on both large regions. Use [branch F](../joint0003/README.md#joint-placements), charging 60 and 66 in region 0, and 126 and 210 in region 1. We need the [marked-row comparison](../row270/README.md#one-ternary-row-in-nine) with 60 in region 0 and up to four rows removed. All 517 mixed labels remain in the comparison.

In a large region $z$ there are originally 81 rows modulo 243. Every retained row has full binary width. Write $n$ for the number of retained rows, so $77\le n\le81$. Only 162 and 486 can remove rows from the large regions, at most three and one respectively. The class at 270 selects nine of the 81 rows in its region by its condition modulo 27. Mark any $r=n-72$ of its surviving rows there. Set $r=0$ in the other region.

Place 40 on binary quarter 0, and denote the halves of 60 and 100 by $s,h$. The lower bound for the sum of singleton lengths at 5, in thousandths, is

$$
L_q=208+240[z=0]+200[q=0]+200[z=0][q\equiv s\pmod2]+40[q\equiv h\pmod2].
$$

On marked rows add 200. This counts 10 and 250, then 30 and 150, then 40, 60 and 100, and finally 270. At cap $d/1000$ write $H(x)=(\min(800,x)-d)_+/(1000-d)$. Only this truncated discount is used, even where $L_q+200>1000$.

For each choice of $s,h$, sort the four values of $H(L_q)$ increasingly into $u$, and those of $H(L_q+200)$ into $v$. The [level set proof](../loss0100/README.md#sorting-the-discount) places the smaller discounts in the inner columns, then in the inner rows. Since $u\le v$ componentwise and $n-r\ge72$, the inner 27 rows all use $u$. The mean over the $n$ rows is $w=((n-r)u+rv)/n$.

For each of $u,w$ take $P_k$ to be the minimum over orientations of the sum of the first $k$ entries, for $k=1,2,4$. In increasing order of exact binary ranks $1,2,3,\ge4$ use the vector

$$
((P_4-P_2)/2,\ P_2-P_1,\ P_1,\ P_1).
$$

Call the vectors for $u,w$ respectively $I,M$. The ternary ranks at least 2 use $I$, and rank 1 uses $(nM-27I)/(n-27)$. The [calculation](bands.py) checks the range $[0,H(800)]$ for every coefficient used. For each upper rectangle of ranks the binary prefix has two or four quarters or is contained in the innermost quarter. Its ternary prefix either lies within the first 27 rows or is all $n$ rows. Thus the integrated saving on that rectangle is bounded below by the proposed saving. The nonnegative increasing supermodular rank-zero term of the high or mixed comparison is a nonnegative sum of upper rectangle indicators by finite differences. This proves the saving before telescoping, as in the marked-row comparison.

For a pure label with binary valuation $1,2,\ge3$, take respectively $P_k/k$ with $k=4,2,1$. Use $w$ when $9\nmid m$ since the binary cylinder then occupies the same fraction in every retained row. Otherwise use $u$. The unlisted labels prime to 5 use the lowest entry from $u$. All other charges are unchanged.

## Verification

A filename gives a geometry and a triple, with `J` denoting either large region. Each file excludes precisely the indicated set for the purpose of the count. The [verifier](check.py) maximizes over joint destinations using the summed charges. Positive normalized margins contradict the comparison required of any cover. The [first replay](replay.txt) and the [second replay](confirm.txt) use different mixed price kernels, and share the regional summation. The first subtracts lower bounds on strip increments from the Note 25 prices. The second combines signed events before rounding. Their minimum floors at scale $10^{15}$ are 296206164 and 296206165. The [audit](audit.txt) enumerates 16,384 assignments, checks that the 147 files do not overlap and tests 384,480 prefix inequalities. The files use 8,931 regional tests.

Use the [external inputs](../choice389/README.md#replay) and the [accelerators](../col88/README.md#reproduction). Omitting the last option of the second command gives the slower Python implementation of the signed events.

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2 --fast
python3 -Bu check.py "$NOTE25" "$UPDATE" 2 --signed
python3 -B audit.py
~~~
