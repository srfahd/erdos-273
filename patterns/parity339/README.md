# The signature (11, 2) forces even residues at 66 and 96

**Fahd AfwAllah** · 25 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

**Conditional result.** Use the [Pérez archive](https://github.com/sergiopereez/erdos-273/releases/tag/notes-1-25-v1) with the hypotheses of the [adaptive proof](../adaptive339/README.md) concerning rank comparison, low remainders, high cell bounds and assignment inequalities. The input estimates have not all been independently derived.

In the translated coordinates of configuration 339 assume

```math
(a_4,a_6,a_{12},a_{16},a_{18})=(1,1,3,2,5),
```

with even residues at 10, 22, 28, 30, 40, 42 and 60, as in the [root restrictions](../case339/README.md) and [the extension at 22](../adaptive339/README.md). Suppose the residues at 36 and 72 have the [signature](../case339/README.md#a-restriction-for-36-and-72-together) of $(11,2)$. **Any such covering by distinct moduli $m=p-1$, $p\ge5$ prime, must contain both 66 and 96, each with even residue.** No largest modulus is prescribed. This leaves the even placements open.

## Proof

Remove the five displayed classes and the two at 36 and 72. At the representative, the remaining region sizes modulo 144 are $(21,21,20,0,0,4)$ in the order $z=3s+j$ of parity $s$ and residue $j$ modulo 3. The checker enumerates all $36\cdot72$ pairs. Exactly 18 match this signature. Equal signatures match the compressed profiles and all remaining individual pure prices by independent permutations within each parity. These permutations transport the necessary inequalities. In particular the markers at 28 and 88 have only binary requirements before the three low primes.

Treat $m=66$ and $m=96$ separately. Suppose the class at $m$ is absent or odd. We can assign it to region 5. Indeed we can insert it if absent, or move it if its region is already covered by the removed classes. Split only on the two parities of 88, inserting 88 if absent. For the even labels 30, 42 and 60 set prices in region 5 to zero. Apart from the stated restrictions, all remaining assignments are free.

Use the [domain transfer lemma](../case375/README.md#domain-transfer-lemma) on the remaining domain. Use the [adaptive tests](../adaptive339/README.md) with cap variations at 7 and 11 controlled by 28 and 88. Apply the joint pure price in the three even regions on the larger domain before removing 36 and 72. The checker confirms that each of its six individual pure prices in each such region agrees with the corresponding price on the reduced domain. The same deduction therefore applies, as in the [even pair exclusion](../even339/README.md). When the class at 96 is assigned to region 5 it is included there at its individual price.

Each of the four [weighted tests](../case375/README.md#verifying-a-weighted-test) bounds all high charges satisfying the input inequalities, with no particular allocation held fixed. The following normalized margins have been multiplied by $10^{15}$ and rounded down.

| Assumed odd | Region tests | With varying caps | Margin for even 88 | Margin for odd 88 |
|---|---:|---:|---:|---:|
| 66 | 87 | 11 | 69731389027 | 54315148095 |
| 96 | 78 | 9 | 11718483690 | 11577535478 |

Both alternatives for 88 give contradictions in each row.

## Replay

Prepare NOTE25 as in the [375 calculation](../case375/README.md#replay). In this directory run

~~~sh
python3 -B check.py "$NOTE25" --fast
~~~

The [output](replay.txt) uses the integer accelerator. Omitting the flag selects the slower pure Python low prices. The optional search uses the [priorities dependencies](../priorities/README.md#replay). It may try increments of the first cap at 5 as a heuristic. The exported tests always restore that cap to its constant base value, and the integer checker recomputes all prices. No validity of the heuristic or convergence of the optimizer is required.

~~~sh
c++ -O3 -std=c++17 -fPIC -shared ../priorities/quick.cpp -o ../priorities/quick.so
python3 -Bu search.py "$NOTE25" /tmp/new-parity339.json.gz
~~~
