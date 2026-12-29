# Locating 180 in 333T by shortening the target at 280

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In `333T-1010Y` **180 lies in region 0**, the progression of 30 modulo 6 in the transformed coordinates.

Suppose otherwise. The [first comparison](../where180T/README.md) puts 180 in the odd half of region 1, code `110` or `111`. By [the placement and digit restrictions](three.md) there are five distinct digits modulo 5, which we denote by
```math
 A=[10],\qquad B=[30],\qquad H=[40]=[60]=[240],\qquad
 G=[70]=[210]=[270],\qquad F=[150]=[100],
```
where brackets denote the residue of the indicated class. Use $x=2q$ with 28 at even $q$, 112 at $q=0\bmod8$ and 40 at $q=1\bmod4$. In region 0, 750 occurs, and 240 occurs in octant 3 or 7. Let $Y$ be the ninth of 270.

## Physical comparisons

Start with the [ordinary calculation for the last two comparisons](three.md#the-remaining-digits). Include $1/125$ for 750 throughout region 0. This time include the full length $1/5$ of 240 at its octant in that region, in all the physical sums used for the mixed discount and the high and pure terms. Use **no overlap credit**. For `G` with parity string ESL also distinguish all nine [locations of 400](README.md#the-physical-calculation), including the small or absent alternative. Otherwise leave 400 unrestricted. The nominal sum at 5 is at most $936/1000$. No other physical width changes. In particular the 36 pairs of positions at 336 and 378 remain available in region 1.

Use the following four exhaustive cases at $280=8\cdot5\cdot7$. Maximize the weighted low price at 280 on odd residues modulo 8 in `S` and even residues in the remaining cases. For transformed large residues the four possible quarters of $q$ are thus maximized jointly over both large regions. The only modified mixed prices below are in region 0. The restrictions on the actual price residues are unchanged by modifications of the depths in a kernel.

## The ninth of 270

On $Y$, 70 contributes nothing since 270 covers its digit $G$. In case `G`, 280 also has digit $G$ and contributes nothing on the same ninth. This statement concerns the support of the singleton measure on the actual list, before [compression and telescoping](../rederive339/README.md#compression-and-one-hand-calculation).

Use the [shortening on one ninth](../fine70/README.md#when-270-has-digit-g) for 70 in every case, and jointly for 70 and 280 in `G`. To see the simultaneous version, after binary compression at each row, each shortened class has its binary initial interval in at most 72 rows. Both classes may be assigned the same initial 72 rows by ternary compression. At each binary position every other indicator is constant on the outer 54 rows after the first 27. Within this outer strip the two shortened indicators therefore have the full binary intervals on the first 45 rows and are both absent on the last nine. If a binary interval is empty this description still applies.

Hence the compressed bound is the mixture of the full kernel and a kernel putting **all** the indicated labels at ternary depth two, with weights $5/6$ and $1/6$. The latter kernel puts them only on the first 27 rows. This works for arbitrary prefixes in the same order. The rank-zero correction omits all labels divisible by 5. In particular the mixture uses the same rank-zero discount at both endpoints.

## The four cases

* **S.** The class at 280 is small or absent. Use the ordinary price for 280 and the shortened charge for 70. This also covers absence by a nominal choice in the small parity.
* **G.** The class is large with digit $G$. Use the simultaneous shortening just proved.
* **H.** The class is large with digit $H$, $A$ or $B$. For $A$ or $B$ it is already covered by 10 or 30 throughout region 0. For $H$ it is covered at even $q$ by 60, in quarter 1 by 40 and on one octant of quarter 3 by 240. Thus wherever its actual quarter lies, at most **one octant** of its binary support is needed in this region. Intersecting with any whole-region, half or quarter test preserves this bound. Give 280 binary depth four in both kernels for 70. This keeps at most the length of one octant in the initial interval calculation and retains its full charge in region 1.
* **F.** The class is large with digit $F$. Its event at 5 avoids the child of 150 throughout region 0. Use the calculation below.

### Using the forbidden child of 150

In `F`, if the cap $i/1000$ at 5 exceeds $448/1000$, keep the ordinary depth of 280. Otherwise the physical singleton list has length sum at least $448/1000$ from 10, 30, 150 and 250 alone, so there is no spare-capacity adjustment on the full list. With $\gamma=1000/(1000-i)$ the event of 280 on the 5-axis has mass at most
```math
 \gamma\left(\frac15-\frac1{25}\right)
   =\frac34\,\frac{\gamma}{5}+\frac14\,\frac{\gamma}{25}.
```
Between the two endpoints all other positive-depth event indicators in the initial-interval calculation are constant. On that interval the contribution of the target at 280 is present for three quarters of its length. This gives the [two-endpoint calculation](../fine70/README.md#when-100-and-150-have-digit-g), with 280 in place of 70. Each endpoint can use its own rule for the shorter lists in the telescoping step. On $Y$ the event of 70 is absent in both endpoints.

Apply the shortening of 70 separately to each endpoint. With ordinary ternary depth at 70 the weights are $15/24$ and $5/24$ for ordinary and deep 5-depth at 280 respectively. With deep ternary depth at 70 the weights are $3/24$ and $1/24$ in the same order.
These are successive averages of upper bounds. They require no independence of the two targets.

## Verification

The [verifier](end.py) rounds each mixed price upwards in each kernel and then rounds the weighted mean upwards. It uses [17 weight files](at280/) in [96 comparisons](end.txt), applying both possible octants of 240 to both codes of 180. The four margins on each line are in order `110/3`, `110/7`, `111/3`, `111/7`. Each is multiplied by $10^{15}$ and rounded down. The 8,220 tests include 2,812 double events. The minimum normalized lower bound is **6,105,544,949** in these units. All margins are positive, excluding the assumed placement of 180.

Use [the external inputs](../choice389/README.md#replay) and run from this directory. The optional flags `--fast --paired` enable the integer accelerators. Use `--cross` with these flags to check each virtual price against the direct Python calculation.

~~~sh
python3 -Bu end.py "$NOTE25" "$UPDATE"
~~~
