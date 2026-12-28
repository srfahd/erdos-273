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

The [initial 21 comparisons](paths.gz) and [26 further comparisons](extra.gz) have disjoint prefixes. They use 2,276 tests and 7,756 shape terms in total. The [integer replay](replay.txt) and [independent calculation](confirm.txt) give lower bounds of $3923254102/10^{15}$ and $3923254103/10^{15}$ respectively on the smallest normalized margin. The rounding convention is [as above](../wide389/README.md#whole-region-comparisons). Every covered prefix therefore contradicts a necessary inequality for a covering system.

The [audit output](audit.txt) records the remaining words and checks all 10,368 tuples before normalization, including inactive regions. Of 1,536 normalized tuples, 1,471 are excluded. In the 65 words left, the first letter is 0 and the second and fourth letters belong to 0 or 1. Thus the corresponding three moduli must lie in the two large regions. Before relabeling these were exactly 3 and 5 modulo 6. A missing class could have been placed nominally in region 3, contradicting the same conclusion. If a class had no private point it could be removed from the cover, also a contradiction.

## Consequences at 70

Suppose 70 is absent or has an originally even residue. It can be given code 3. Only three of the 65 words have this sixth letter, namely `0100130`, `0100133` and `0101130`.

Normalize 28 to residue 0 modulo 4 by a simultaneous interchange of the second binary digit on the transformed even parity. This preserves the grid and every region choice. Append two bits for 40 and 60, in this order, with 0 for agreement with 28 modulo 4 and 1 for disagreement. At both large regions use the whole domain and its two halves. These are precisely [the half comparisons](../force389/README.md#proof-at-1034) with the actual domain for $(10,6)$, the combined cell bounds and the region choices of each word. Sum all compatible prices before maximizing. A class of binary valuation one can pay on both halves. Use [the two increments](../halves339/README.md#combining-the-tests) and their common choices at ternary rank zero for the high charges.

The [eight additional comparisons](split.gz) exclude every bit pair for `0100133` and `0101130`. The [first replay](split.txt) and the [second calculation](split-confirm.txt) both give a minimum scaled margin of 3,638,267,989. The [audit](audit.txt) enumerates 41,472 tuples with code 3 at 70 including all three underlying binary digits. The only possible normalized word with that code is now `0100130`. Thus 63 of the original 1,536 words remain overall, 62 with code 0 at 70 and one with code 3.

**If 70 is absent or has an even residue**, then 22, 66 and 88 all occur with odd residues and private points, and

```math
 a_{30}\equiv a_{60}\not\equiv a_{42}\equiv a_{66}\pmod6 .
```

Indeed `0100130` has those placements. If any of 22, 66 or 88 lacked a private point, remove that class alone. It could then be given a nominal destination contradicting the same unique word. The restriction on 70 is preserved.

In particular, if 30 and 42 agree modulo 6, **70 must occur with an odd residue and have a private point**. Indeed removing it if redundant would contradict their agreement. If an originally odd 70 can be removed in another situation, any private points obtained by the first argument apply to the reduced cover. They need not be private in the initial cover.

## Scope of the reduction

These are seven coarse decisions. The surviving words do not describe complete residue assignments or feasible covers. In particular the [simultaneous tests](../arms389/README.md) concern finer placements within some of these words. For example, they remove certain assignments with words `0100100` and `0100130`. They leave other placements within those words unresolved.

The [reuse check](reuse.py) computes every new margin obtained by keeping the initial 21 test combinations fixed and prescribing a surviving word instead of the original prefix. For each comparison, subtract the difference between the new and old aggregate charges of the seven labels from its unnormalized margin. Leave the other charges unchanged. The [best scaled bound for each word](reuse.csv) is negative in all 115 cases. Even the closest, `0001133`, has best bound $-152823879877$ in the scaled units. The 26 additional comparisons close another 50 words by changing the combinations. Repeating the [same experiment with all 47 comparisons](after.csv) gives a negative bound at each of the 65 remaining words. This tests each combination individually. It gives no obstruction to other weights.

## Replay

Set `NOTE25` and `UPDATE` following [the setup](../choice389/README.md#replay). In this directory run

~~~sh
python3 -B audit.py
python3 -Bu check.py "$NOTE25" "$UPDATE" --fast
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 6
python3 -Bu check_halves.py "$NOTE25" "$UPDATE" --fast
python3 -Bu confirm_halves.py "$NOTE25" "$UPDATE" 5
python3 -Bu reuse.py "$NOTE25" "$UPDATE" --fast
INCLUDE_EXTRA=1 python3 -Bu reuse.py "$NOTE25" "$UPDATE" --fast
~~~

The optional accelerator is selected by `--fast`. The last argument of each independent calculation is the number of workers. For the numerical search use [the search dependencies](../priorities/README.md#replay). The first four searches can run in parallel. The last two read earlier orders and caps as starting points. [The selection list](origin.txt) maps each prefix to a search run and a source key. A trial obtained for one assignment can be tested at any other assignment by recalculating the prices. Only the exact replays establish an exclusion.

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

For the [extra prefixes](sources.txt) reprice the first set of orders and use each group of additional runs to seed the next one. To reproduce the two files, compare decompressed JSON. The search solver may choose a different basis on other installations.

~~~sh
for batch in 'A B C near 0100 0101 0130 0131' 'D E F G' 'I J K'
do
  for run in $batch
  do
    python3 -Bu search.py "$NOTE25" "$UPDATE" "$out" "$run" ../wide389/cert.json.gz &
  done
  wait
done
python3 -B assemble.py "$out" --extra
~~~

For the half comparisons run the following in a POSIX shell. The first three runs store successful proposals in separate `two.gz` files. Combine the two nonempty dictionaries without changing any record. The final four commands probe the remaining word using the previous certificates as a source of orders.

~~~sh
for word in 0100130 0100133 0101130
do
  python3 -Bu halves.py "$NOTE25" "$UPDATE" "$out/$word" "$word" &
done
wait
python3 -B merge_halves.py "$out"
for bits in 00 01 10 11
do
  python3 -Bu probe70.py "$NOTE25" "$UPDATE" "$out/probes" "$bits" &
done
wait
~~~

The [diagnostic trace](probes.csv) gives floating-point objectives in thousandths. At the sixteenth solve, in order 00, 01, 10 and 11, the objectives were approximately $-0.259,-0.340,-0.431,-0.425$. None gives a positive proposal. This leaves every bit pair open within `0100130` under these tests.
