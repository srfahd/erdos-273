# Seven forced placements in 1,006 pairs of case 389

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional statement

Assume the external estimates of [choice389](../choice389/README.md#weighted-proof), including the ordinary ridge-four table with its localized error, and the [shared half comparisons](../halves339/README.md#combining-the-tests). Suppose a finite cover by classes at distinct moduli $m=p-1$, with $p\ge5$ prime, has

```math
(a_4,a_6,a_{12},a_{16},a_{18})=(0,1,2,2,0),\qquad a_{10}\equiv 1\pmod2.
```

Write $(a,b)=(a_{36},a_{72})$ in standard ranges, inserting zero if missing. Assume

* Each of $a,b$ is even or congruent to 1 modulo 6.
* Neither $a$ nor $b$ equals 6 or 30.
* If $a\equiv10\pmod{12}$ and $b\equiv22\pmod{24}$, then $a\equiv b\pmod9$.

These conditions define 1,006 pairs, including $(10,34)$. [The preceding result](../class28/README.md) already forces 28 and 40 to be present, odd and to have private points. **Each of 22, 30, 42, 60, 66, 70 and 88 must also occur with an odd residue and a private point.** Moreover, for some ordering $(R,S)$ of 3 and 5 modulo 6, their placements satisfy

```math
 a_{30}\equiv a_{60}\equiv R\pmod6,\qquad
 a_{42}\equiv a_{66}\equiv S\pmod6.
```

Here a private point of a class is an integer covered by that class alone. The tests in this directory leave this one arrangement up to symmetry. They impose no conditions on the remaining labels.

## Proof at (10,34)

Remove the classes at 4, 6, 12, 16, 18, 36 and 72. Translate by one and interchange ternary digits 0 and 1 on the now odd integers as in [choice389](../choice389/README.md#statement-and-domain). With $z=3(x\bmod2)+(x\bmod3)$ in these coordinates, the free counts in regions 0 through 5 modulo 144 are $(24,24,0,6,0,5)$. The two full regions of the original odd parity can be exchanged by permuting the first ternary digit on transformed even numbers. Normalize 30 to region 0 if it serves either of them. On that entire parity, including the empty region, interchange the two values of the second binary digit if needed, so that 28 has residue 0 modulo 4. Such digit permutations preserve congruence classes at every allowed modulus because each modulus is even. They preserve the free domain.

Encode the placements at 30, 42, 22, 60, 66, 70, 88 in that order. For multiples of 3 use the live region codes 0, 1, 3 and 5, with code 1 omitted for 30 by symmetry. For the other labels use 0 for transformed even and 3 for transformed odd. Missing labels and labels serving no free point can be assigned any allowed destination, since the price of a zero contribution is bounded by every permitted price.

The [whole-region certificates](whole.json.gz) use 14 prefixes. The only paths left are the prefix 0101 and the full path 0100100. On 0101, 40 and 60 are both transformed even. Append two bits after a hyphen for the placements of 40 and 60 modulo 4, using 0 for residue 0 and 1 for residue 2. The [half certificates](half.json.gz) cover this prefix for the bit pairs 00, 01 and 10. For 11 they split once more on the destination of 66. The [checker](check.py) enumerates 6,144 normalized tuples including both bits even when unused. It finds exactly one exclusion for each tuple except the four with path 0100100.

The comparisons use [weighted region prices](../choice389/README.md#weighted-proof), including individual pure maxima before any further removals. For halves, add all charges before maximizing over the possible regions and halves of a given label. The [half rule](../halves339/README.md#combining-the-tests) bounds the high labels by the common whole-region charges and their binary increments. No extra classes are reserved and there are no assignment discounts.

| Comparisons | Leaves | Region tests | Shape and half terms | Least normalized margin times $10^{15}$ rounded down |
|---|---:|---:|---:|---:|
| Whole | 14 | 828 | 2,107 | 4,391,837,702 |
| With halves | 7 | 603 | 1,478 | 64,352,270,720 |

The strictly positive margins contradict required coverage. Hence only 0100100 can remain. This gives the stated arrangement after reversing the relabeling. A missing label among the seven could have been placed at code 3, contradicting the unique remaining path. A label with no private point could be deleted while preserving the cover, giving the same contradiction.

## Transfer

The [finite check](lift.py) works in the original coordinates and examines all $36\cdot72$ pairs. It requires the two original odd regions and the empty odd region to agree pointwise with the template. In the original even parity, it chooses a single permutation of the three regions and a subset in each to match the sorted widths of the template modulo 9 with no larger multiplicities modulo 16, 18, 36, 48, 72 and 144. This is the [whole-region transfer](../choice389/README.md#extension-to-all-1296-pairs-with-even-36). The choices are made once before any low assignments. The rule succeeds on precisely the stated 1,006 pairs. Of these, 962 allow the identity and the remaining 44, with $b=42$ or $66$, require an exchange.

The changed regions are used only whole. All physical subdivisions of the original odd parity are preserved, including the halves used here and any further binary subdivisions there. The common permutation on the other parity relabels destinations for all classes at once, fixing the set of allowable placement choices and preserving the shared charges. A class serving no selected position may again be assigned freely. In particular, if any of the seven serves no selected position it can be given code 3. This proves the same conclusion for all 1,006 pairs.

## Replay

Set NOTE25 and UPDATE as in [the earlier instructions](../choice389/README.md#replay). From this directory run

~~~sh
python3 -B lift.py
python3 -Bu check.py "$NOTE25" "$UPDATE" --fast
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 1 whole
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 1 half
~~~

Compare [lift.txt](lift.txt), [replay.txt](replay.txt), [confirm-whole.txt](confirm-whole.txt) and [confirm-half.txt](confirm-half.txt). Omit `--fast` for pure Python. The [independent calculation](confirm.py) works from the original grid, pricing 517 mixed labels, 33 pure labels and 16 tail groups. It enumerates compatible assignments modulo $\gcd(m,12)$ and eliminates the two nonnegative half increments directly using their fixed sum. This may yield slightly larger margins than bounding surplus positive coefficients by the whole charge.

The [optional floating-point search](search.py) uses the [priorities dependencies](../priorities/README.md#replay). It starts with low test orders and caps from class28, slices389, without28 and mix389. It recalculates prices on the domain above, with no reservations. The second pass reuses candidates from the first. Run it in a fresh output directory and replay the resulting proposals with the exact scripts before drawing conclusions.

~~~sh
python3 -Bu search.py "$NOTE25" "$UPDATE" /tmp/new-force389
~~~
