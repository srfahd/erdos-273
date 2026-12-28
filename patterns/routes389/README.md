# Three more necessary classes at (10,6)

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [combined high estimates](../high389/README.md) and [the parity theorem](../trim108/README.md), including the external estimates of Sergio Pérez specified there. Consider a finite cover of the integers by single residue classes at distinct moduli $m=p-1$, with $p\ge5$ prime. Take case 389,

```math
 (a_4,a_6,a_{12},a_{16},a_{18})=(0,1,2,2,0),\qquad a_{10}\equiv1\pmod2 .
```

Suppose $(a_{36},a_{72})$ is one of the following twelve pairs.

| Residue at 36 | Residues at 72 |
|---:|---|
| 10 | 6, 22, 30, 70 |
| 22 | 6, 30, 46, 70 |
| 34 | 6, 22, 30, 46 |

Then **each of 30, 42 and 60 must occur with residue 3 or 5 modulo 6 and with a private point**. This uses no additional placement assumptions. In particular there are no reservations at 96, 108, 162, 192, 256, 486 or 768.

## Proof

Use [the transformed regions](../wide389/README.md#reduction-to-two-grids). The representative $(10,6)$ has free counts $(24,24,0,4,0,6)$ modulo 144. The [grid audit](audit.py) gives the same grid for all twelve pairs by permuting the first ternary digit and, within each first digit, permuting the second, on the transformed odd parity. It matches actual binary columns modulo 16. The maps preserve congruence partitions for every even modulus by leaving other digits unchanged.

The parity theorem puts 28 and 40 on the transformed even parity, along with 10. Exchange the two large regions if needed to normalize 30. Use the same [whole-region prices and placement codes](../wide389/README.md#whole-region-comparisons) as for $(0,6)$. Specify the destinations of 30, 42, 22, 60, 66, 70 and 88 in order. The alphabets of the seven positions are

~~~text
035   0135   03   0135   0135   03   03
~~~

For each multiple of 3 the code is its region. For each other modulus, code 0 allows both large regions and 3 both small ones. A class serving no free point may be assigned nominally. A prefix constrains no subsequent letter.

The [21 weighted comparisons](paths.gz) have disjoint prefixes. They use 1,169 tests and 3,302 shape terms in total. The [integer replay](replay.txt) and [independent calculation](confirm.txt) give lower bounds of $3923254102/10^{15}$ and $3923254103/10^{15}$ respectively on the smallest normalized margin. The rounding convention is [as above](../wide389/README.md#whole-region-comparisons). Every covered prefix therefore contradicts a necessary inequality for a covering system.

The [audit output](audit.txt) records the remaining words and checks all 10,368 tuples before normalization, including inactive regions. Of 1,536 normalized tuples, 1,421 are excluded. In the 115 words left, the first letter is 0 and the second and fourth letters belong to 0 or 1. Thus the corresponding three moduli must lie in the two large regions. Before relabeling these were exactly 3 and 5 modulo 6. A missing class could have been placed nominally in region 3, contradicting the same conclusion. If a class had no private point it could be removed from the cover, also a contradiction.

## Scope of the reduction

These are seven coarse decisions. The surviving words do not describe complete residue assignments or feasible covers. In particular the [simultaneous tests](../arms389/README.md) concern finer placements within some of these words. For example, they remove certain assignments with word `0100100`. They do not remove that entire word.

The [reuse check](reuse.py) computes every new margin obtained by keeping the 21 test combinations fixed and prescribing a surviving word instead of the original prefix. For each comparison, subtract the difference between the new and old aggregate charges of the seven labels from its unnormalized margin. Leave the other charges unchanged. The [best scaled bound for each word](reuse.csv) is negative in all 115 cases. Even the closest, `0001133`, has best bound $-152823879877$ in the scaled units. This only tests those particular combinations.

## Replay

Set `NOTE25` and `UPDATE` following [the setup](../choice389/README.md#replay). In this directory run

~~~sh
python3 -B audit.py
python3 -Bu check.py "$NOTE25" "$UPDATE" --fast
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 6
python3 -Bu reuse.py "$NOTE25" "$UPDATE" --fast
~~~

The optional accelerator is selected by `--fast`. The last argument of `confirm.py` is the number of workers. For the numerical search use [the search dependencies](../priorities/README.md#replay). The first four searches can run in parallel. The last two read earlier orders and caps as starting points. [The selection list](origin.txt) maps each prefix to a search run and a source key. A trial obtained for one assignment can be tested at any other assignment by recalculating the prices. Only the exact replays establish an exclusion.

~~~sh
out=$(mktemp -d)
for run in extended hot broad finder
do
  python3 -Bu search.py "$NOTE25" "$UPDATE" "$out" "$run" ../wide389/cert.json.gz &
done
wait
for run in focus last
do
  python3 -Bu search.py "$NOTE25" "$UPDATE" "$out" "$run" ../wide389/cert.json.gz
done
python3 -B assemble.py "$out"
~~~
