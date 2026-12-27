# An odd gap after deleting 28, 36 and 40 in case 389

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

**Conditional result.** With the six classes fixed as below, deleting the classes at 28, 36 and 40 leaves an odd integer uncovered. The conclusion holds for every placement of 36 and 72, including absence.

Consider the [seven remaining targets of case 389](https://github.com/sergiopereez/erdos-273/blob/ed6ea538330d6f13715472b260fc74db45e1bc7d/updates/2026-12-27/profiles/targets176.txt) in Sergio Pérez's 27 December update of [Erdős #273](https://www.erdosproblems.com/273), together with the pair (10,3) that this update reports excluded. In each of these eight pairs, **at least one of the classes at 28 and 40 must occur with an odd residue**. Here odd means the parity of the residue at 10 in the coordinates below. No placement is imposed on 22 or 30.

The first five pairs in our table use the comparison and numerical inputs of [Notes 1–25](https://github.com/sergiopereez/erdos-273/releases/tag/notes-1-25-v1). For the last three we also assume the ordinary high cell bounds in the ridge-four package of [the 27 December update](https://github.com/sergiopereez/erdos-273/releases/tag/partial-2026-12-27), with their prerequisites. We have not independently derived all these inputs. These tests do not require any of the update's pair exclusions, nor its conclusions concerning 30.

## Statement and domain

Assume a finite cover by classes with distinct moduli of the form $p-1$ for primes $p\ge5$. Suppose

```math
(a_4,a_6,a_{12},a_{16},a_{18})=(0,1,2,2,0),\qquad a_{10}\equiv1\pmod 2,
```

and suppose the pair $(a_{36},a_{72})$ is a row of the table. Remove the seven specified classes at 4, 6, 12, 16, 18, 36 and 72. This leaves a set modulo 144. The checker counts its remaining positions after also applying 10 on the period 720 by counting each even address five times and each odd address four times. In the actual weighted comparisons the class at 10 remains a low label with prescribed parity.

Suppose neither 28 nor 40 occurs with odd residue. Insert any absent one with even residue. Translate all classes by one, so 10 now has even residue and 28 and 40 have odd residues. On the now odd numbers switch the first ternary digits 0 and 1 while leaving higher digits unchanged. This transformation preserves congruence modulo every allowed modulus because each modulus is even. In the calculation modulo 144 it adds or subtracts 64, which fixes the binary coordinate and changes the residue modulo 9 by one. The maps on the full common period act by digit permutations in prime-power coordinates as in [the relabeling lemma](../residual339/README.md#reduction-to-three-representatives).

A region is indexed by $z=3(x\bmod2)+(x\bmod3)$ after these transformations. Regions 2 and 4 are empty. Insert 30 arbitrarily if absent. Move any class at 30 pointing to an empty region to a nonempty one. At (10,3) a single certificate allows 30 to be assigned freely. At (6,3) check all four choices 0, 1, 3, 5 separately. If 72 is even in the original coordinates, the only original odd class among the seven removed was at 6. Hence both transformed even regions 0 and 1 are full. Exchanging their first ternary digits only on even numbers preserves all seven classes and all prescribed parities. It suffices to check 0, 3 and 5 in that case.

## Weighted proof

For each remaining branch use the [weighted comparison at 375](../case375/README.md#verifying-a-weighted-test). Each test applies to a whole region. It specifies constant caps, singleton 5 and a permutation of the 517 listed labels involving 5, 7 or 11. The checker recalculates the joint low prices, the direct individual pure maxima on the whole domain, the unlisted upper cost and the profile for each of the 96 high cells. It adds the weighted prices for each label before maximizing over assignments. The only prescribed assignments are the parities at 10, 28 and 40 and the selected region at 30 when a split is used.

The integer multipliers of the shape inequalities are the only auxiliary bounds used. There are no assignment masks, direct clipping of mixed prices, variable caps within a test or extra payment credits. In the [checker](check.py), the inherited choice of code `"0"` with no cap requests individual pure maxima, so no additional class is deleted or charged by a joint estimate. Only sorted row widths and the pure maxima in each region enter the prices. In particular, if another region admits a subset with the same sorted widths and no larger pure maxima, the same inequalities still give a contradiction. This observation requires preservation of the assignment choices, including the symmetry for 30.

The original high upper allowance is obtained from the two Note 25 tables as in case375. For the last three pairs replace only the outer table by ridge-four's ordinary table, assign its localized error profile to the 96 cells and keep 64 common units at scale $10^{16}$. The [table reader](prices.py) pins both input digests and checks the allowance $0.1063892636665223$. Each weighted sum uses a single set of rates. We use no adaptive high deduction.

| Pair | Leaves | Region tests | Shape multipliers | Minimum normalized margin times 10^15 rounded down |
|---|---:|---:|---:|---:|
| (6,10) | 3 | 135 | 221 | 113550616580 |
| (6,66) | 3 | 84 | 260 | 72170944077 |
| (10,34) | 3 | 122 | 269 | 204853022935 |
| (10,6) | 3 | 113 | 282 | 38057028680 |
| (10,3) | 1 | 67 | 134 | 12294776384 |
| (6,3) | 4 | 171 | 325 | 121301447348 |
| (6,22) | 3 | 125 | 228 | 1844915023 |
| (6,30) | 3 | 128 | 220 | 27196468777 |

All margins are strictly positive. This contradicts necessary coverage on every branch, proving the stated disjunction. These tests give no conclusion for placements that satisfy the disjunction.

## Extension to all 1,296 pairs with even 36

Fix the original six classes as above. Suppose the class at 36 is even. For any residue at 72, remove the seven classes other than 10 in the same way as for the eight templates. Use only a subset of the resulting domain, since every cover must still cover this subset. The [exhaustion](lift.py) works directly on all $18\cdot72=1296$ pairs. It finds a single permutation within each triple of regions and a subset in each region with the following properties.

* The three ordered widths after sorting are identical to the corresponding template's widths.
* The maximum multiplicities modulo 16, 18, 36, 48, 72 and 144 are at most the corresponding template maxima.

These are sufficient by the [whole-region price rule](../transport79/README.md#why-this-transfers-whole-region-tests), here with identical widths and no exchange of parities. The permutations and subsets are chosen **once**, before testing the assignment of 30. A label used only on the discarded part may be treated as absent there. If 30 is not serving a selected position, any of its permitted live-region prices is an upper bound for zero. If it is serving selected positions, use the corresponding branch of the template. In a template with even 72, the two full regions of the parity of 10 have identical data. Exchanging these data and the associated assignment variables preserves the comparison. This operation need not map the discarded positions of the actual cover to each other. The labels 28 and 40, under the contradiction hypothesis, are in the opposite parity from 10, exactly as required.

In [the count](lift.txt), the five original-rate templates suffice for 1240 pairs. The remaining 56 comparisons in this calculation use the additional ridge-four input. Specifically, they have $a_{36}$ equal to 6 or 30 and at least one of the conditions

```math
 a_{72}\equiv3,5\pmod6,\qquad a_{72}\equiv22\pmod{24},\qquad a_{36}+a_{72}=36
```

with residues in standard ranges. This describes the method used here and does not prove that the additional input is necessary. For an absent 72 simply insert it with residue zero.

## Deleting three classes creates an odd gap

It follows that in **any cover with the stated six initial classes**, removing the classes at 28, 36 and 40, whenever present, leaves an odd integer uncovered. Indeed, suppose all odd integers stayed covered. Put back the removed even classes unchanged. Replace the removed odd classes by arbitrary even classes at the same moduli, and insert any missing ones with even residue. The even integers stay covered because every modulus is even. The odd integers are covered by the untouched classes. This gives a cover with even 28, 36 and 40, contradicting the preceding calculation.

If 36 is even to begin with, deleting just 28 and 40 leaves an odd gap since 36 does not cover any odd number. If 36 is absent or odd, it can be placed at 10 modulo 36 in the contradiction argument, so the five original-rate comparisons suffice in this case. This reasoning does not show that an individual one of the three deleted classes has a private point. It gives no contradiction when the required odd gap is present.

## Replay

Set NOTE25 as for [case375](../case375/README.md#replay). Set UPDATE to the absolute path of the extracted `Erdos-273-2026-12-27-update` directory. Leave its package archives compressed. The [certificate](cert.json.gz) contains all orders and multipliers.

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" --fast
python3 -B lift.py
python3 -B confirm.py "$NOTE25" "$UPDATE" 4
~~~

Compare [replay.txt](replay.txt), [lift.txt](lift.txt) and [confirm.txt](confirm.txt) respectively. The [second calculation](confirm.py) reads the raw tables and uses the independent [rank kernel](../rederive339/kernel.py) and [high-charge elimination](../rederive339/rebuild.py). It keeps the original addresses and permutes just the six region names. It evaluates all 23 leaves using the 33 pure labels, 517 other listed labels and 16 tail groups. Its columns are the two starting residues, the transformed region of 30 (−1 for unrestricted) and the normalized margin rounded down at scale $10^{15}$. It retains exact rational coefficients for the high terms, so some minima increase by one unit relative to the integer verifier. Both give 1844915023 for the global minimum. The last argument of `confirm.py` is its number of worker processes.

For the first command omit `--fast` for pure Python. Omitting its UPDATE argument checks only the five pairs that need the original inputs. The optional [search](search.py) uses the [priorities dependencies](../priorities/README.md#replay), including the floating-point accelerator. Regenerated proposals can differ and require their own exact replay.

~~~sh
python3 -Bu search.py "$NOTE25" /tmp/new-389.json.gz "$UPDATE"
~~~

## Remaining placements

The [odd-36 calculation](../odd389/README.md) strengthens the gap result by removing only 28 and 40 even when 36 is odd. It still leaves three parity choices when both 28 and 40 occur.

The [probe](probe.txt) fixes the pair at (6,10), gives 10 and 22 odd residues, and assigns 30 and 42 to different live odd regions. It runs the ordinary ridge-four comparison for each of the three remaining choices. In the transformed coordinates of the output the original odd parity is tag 0 and the original even parity is tag 3. After 80 iterations the three objectives are about −0.00436549, −0.00180901 and −0.00131873. These are floating-point diagnostics only. They neither exhibit covers nor rule out other certificates. With the optional search dependencies installed run

~~~sh
python3 -Bu search.py "$NOTE25" /tmp/unused-389.json.gz "$UPDATE" --probe
~~~

This mode writes only to the terminal.
