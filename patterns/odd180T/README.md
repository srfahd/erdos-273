# Locating 180 in 555T

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In `555T-1010Y` **180 lies in region 0**, the progression of 30 modulo 6 in the transformed coordinates.

The [first comparison](../where180T/README.md) shows that the only remaining alternative is the odd half of region 1, the progression of 42. We exclude that alternative here. On the large parity use $x=2q$ with 28 at even $q$, 112 at $q=0\bmod8$ and 40 at $q=1\bmod4$. Codes `110` and `111` distinguish the third of 126 from the other two thirds in region 1.

## The physical calculation

Use the [same domains and locations](../where180T/README.md#physical-comparisons) throughout. In particular 330, 336, 378 and 396 are in region 1 with 336 at even $q$. Keep the full prices of 432 and 576 and the [support bound for unlisted labels](../tail355/README.md).

Use [the three alternatives at 5](../pure576/odd180.md#a-split-at-5). Branch `G270` shortens 70 on the ninth $Y$ of 270. Branches `H0` and `G150` use the H1 overlap saving on quarter 1 of $Y$. Apply H1 also in whole-region tests, where it contributes $40/(4\cdot9(1000-i))$ per unit of tested area at cap $i/1000$. This is just the [partial intersection rule](../pure576/first.md#credits-and-prices). In `H0` use the H0 saving in the even-half test. In `G150` use the shortened event for 70 via 150 at the same caps $i\le448$ as in the original comparison.

Branch `G150` leaves 400 unrestricted. In `H0` and `G270` distinguish the eight possible large octants $s$ of 400 from a small or absent 400. For a large octant [add the length](../pure576/oct400.md#one-octant-across-both-large-regions) $1/25$ at 5 throughout $q=s\bmod8$ in **both** large regions. This can only increase the nominal sums, so any H0 and H1 saving remains valid. The largest sum is at most $928/1000$. Use the physical lengths in the mixed discount and the high and pure bounds. Restrict the weighted low price for 400 to residue $2s\bmod8$ for large octants or its maximum on odd residues for small or absent 400. No other use of 400 is made.

In region 1 add the [lengths at 7](../pure576/first.md#the-octant-of-336) of 336 in one even octant and 378 on one ninth. Maximize **each** high and pure coefficient after sorting over all 36 pairs of these positions. This permits a separate maximum at 336 of the weighted low price over both residues $r\bmod24$ with $r\equiv4\bmod6$ and $r\equiv0\bmod4$.

Both regions have 81 rows. A matrix consists of nine rows of cell coefficients indexed by ninths, each repeated nine times. The [verifier](verify.py) identifies equal rows up to permutation of the columns within each, and equal matrices up to permutation of the rows. For each coefficient it clears the common denominator and uses the ordinary descending binary sort. For a band of width $w$ in the sorted row use entries $0,\ldots,w-1$ for pure terms and $\lfloor w/2\rfloor,\ldots,w-1$ for high terms. The nonaveraged bound uses the maximum of the resulting band means. The averaged bounds use all nine means for pure terms and the six smallest for high terms, followed by maximization over matrices.

## Verification

The [replay](555T/replay.txt) lists the parity string at 112, 352 and 448, the branch, octant at 400 (−1 unrestricted, −2 small or absent), counts of tests and double events per code and the two normalized margins for `110` and `111`, multiplied by $10^{15}$ and rounded down. The 28 files give **152 positive comparisons**, 14,586 tests and 5,540 double events. The minimum is **6,343,198,457**. The verifier recalculates both codes at every prescribed octant, including when a file is reused.

Use [the external inputs](../choice389/README.md#replay) and run from this directory. The optional flags `--fast --paired` enable the integer accelerators. Use `--cross` with these flags to check the virtual mixed prices in Python.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE" 555T
~~~
