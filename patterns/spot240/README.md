# Both lifts of 40 with 30 and a necessary class at 240

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements of the two-region comparison](../spot40/README.md#conditional-theorem). Thus the word is `0100100`, the geometry is `555T`, 150 lies in the progression $R_0$ of 30 modulo 6 and 210 lies in the progression $R_1$ of 42.

**In all eight orientations the private points of 40 in $R_0$ occupy both lifts of its residue modulo 8 to residues modulo 16. Consequently 240 occurs and has a private point.**

## Restriction to one lift

Suppose the private points of 40 in $R_0$ all occupy at most one lift. Delete the other lift of 40 just inside this progression. Other classes cover all points deleted. Leave the trace in $R_1$ unchanged. Use the same binary and ternary normalizations as in [the two-region proof](../spot40/README.md#proof), including the third of 126 in $R_1$. Write $q$ for a binary eighth and $s$ for the quarter of 40. Interchange the two children of this quarter if necessary so that the retained lift in region 0 has $q=s$. This tree permutation transports all finer addresses with them and leaves all the required coarser addresses invariant.

For orientations other than `111` leave 88 at its required parity and impose no condition on 250. For `111`, let $r$ be the quarter of 88. Interchanging 0 and 2 preserves the quarter 1 of 40 and its children. Thus $r=0,1,3$ suffice. For $r=3$ also separate odd 250 from even or absent 250. If 250 is absent, give it a nominal even address. The tag suffix records $r$ with 4 for unspecified, followed by 0 for odd 250, 3 for even or absent, or 9 for unrestricted.

## Comparison

Use the same [physical counts and independent marks](../spot40/README.md#proof) with the following changes.

* Replace the 40 contribution to $1000a$ by $200[z=0][q=s]+200[z=1][q\bmod4=s]$.
* For $r<4$, add $[q\bmod4=r]$ to $11c$ and impose the transformed residue $2r$ modulo 8 at 88.
* In the odd 250 case, impose even transformed parity at 250 and add 8 to $1000a$ on both large regions. In the even or absent case use odd transformed parity without this length. The remaining cases take neither restriction nor length.

Outside region 0 use the original price for 40. In a region 0 test not meeting $q=s$, move 40 last and set its charge to zero. In a test meeting this eighth, replace the binary depth 3 of 40 by 4, leaving its remaining factors intact. The binary support in such a test now occupies exactly one eighth of region 0. This is the [ordinary interval compression](../rederive339/README.md#compression-and-one-hand-calculation) of the shortened support. The shortening acts on the entire price order, including all later increments. The address of the underlying class still projects to the prescribed quarter in both regions, so no additional maximization over a choice of lifts is required.

In [fast mode](four.py) split the histogram into binary ranks 1, 2, 3 and at least 4 for each ternary band. The two last coefficients can now differ in a shallower test. The gross price rounds up, and subtracting one unit from each rounded-up strip price, truncated below at zero, gives a lower bound before applying the discount and rounding the saving down. The [signed mode](../all270/signed.py) combines the terms before rounding. Both modes use depth 4 in the mixed list for 40 when evaluating the restricted support.

All eleven comparisons give positive normalized floors. In units of $10^{-15}$ the minima are 334,290,158 [fast](fast.txt) and 334,290,159 [signed](signed.txt). This excludes every restriction in region 0.

## Consequence for 240

Each lift in $R_0$ specifies exactly one class modulo $\operatorname{lcm}(40,6,16)=240$. If 240 were absent, inserting it at either lift would remove all private points of 40 there. The insertion is admissible since 241 is prime. It leaves the frame, word, six auxiliary placements and hypotheses of the theorem unchanged. The resulting cover contradicts the preceding conclusion. Deleting a redundant 240 would likewise give the excluded case of absence, so 240 has a private point. In particular 240 cannot be contained in 40.

## Verification

The [audit](audit.txt) enumerates 346,192 projected residues and 426 rank profiles. It checks the test intersections and support sizes, including 164 tests omitting 40 among 1,246 tests. Use [the same inputs and accelerators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
~~~
