# A private point of 70 and the necessity of 420 in every geometry

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and external estimates](../trim88/README.md#conditional-theorem). Suppose 88 is absent or has an even residue. Let $R_0,R_1$ be the progressions modulo 6 of 30 and 42 respectively.

**In all 35 geometries, 70 has a private point in $R_0$ congruent to $a_{28}$ modulo 4. In particular 420 must be present and have a private point.**

The [distinct-digit exclusions](../more210/README.md) imply that 70 and 210 agree modulo 5 throughout these geometries. We use only the shared digit and its difference from that of 10. Its difference from that of 30 follows here from the asserted private point.

## Comparison

For `333T` and `555T` use the [first two grids](../half70/README.md). For the other 33 grids repeat the [partial omission](../half70/README.md#partial-omission) with the same 14 cases per grid. Each of the 2,048 assignments of 108, 162, 486, 96, 192 and 256 determines one [geometry](../loss0100/README.md#geometry). For each assignment there are 512 choices of the half of 28, the quarter of 40, the halves of 60 and 100 and the destinations of 198 and 270 before normalizing the binary coordinates. This counts 1,048,576 combinations in all, including 1,024 covered by the first two grids.

Keep the [location constraints](../more210/README.md#domain-and-partition) for the retained labels in each geometry. In particular 420 remains unrestricted. Use the same [mixed, high and pure bounds](../join210/README.md) for a shared digit, including the double event in region 1 when permitted by the cap at 7. Charge 70 on every whole-region test in region 0 and on every test there in the half opposite 28. On tests entirely within the half of 28 in region 0 omit the charge of 70, assuming the asserted private point does not exist. Region 0 uses no improvement in the high and pure estimates from 70.

For a large region with $n$ retained rows start from 81 rows, of which $81-n$ may be lost. For the lower bounds on the excess and mixed discounts retain the $n$ smallest entries after sorting. The ninth marked by 270 then contributes on at least $n-72$ rows. The outer mixed band averages over $n-27$ rows, comprising 45 ordinary and $n-72$ marked rows if 270 is counted there. For upper bounds on high and pure costs retain the $n$ largest entries after sorting. The corresponding outer high band uses the smallest $n-27$ of these, and the rank-one pure estimate uses all $n$. This allows the worst deleted rows separately in each bound. In region 1 the occupied ninth of 270 may coincide with or miss the third of 126. The [width audit](cross.py) uses the [explicit row calculation](../more210/widths.py) over all nine locations.

The [replay](check.py) expands each record `t` as a zero-based index in the concatenated lists of `p` tests of [333T](../half70/) and [555T](../half70/555T/) for the same key. It uses only the test specifications, including the orders of the mixed labels. Each new certificate supplies its own weights and can include additional `p` records. The verifier checks the orders and recomputes all prices on the indicated geometry. Each output row gives the filename, test count, provisional floor omitting 70 throughout region 0 and [lower bound](../half70/README.md#partial-omission) after restoring its required charges. Both margins use units of $10^{-15}$.

## Results

| Large regions | Grids | Files | Tests | Minimum lower bound | Case |
|---|---:|---:|---:|---:|---|
| [Both full](full.txt) | 17 | 238 | 17,823 | 23,781,122,017 | `LSX-0102` |
| [One or both trimmed](rows.txt) | 16 | 224 | 15,730 | 6,002,219,173 | `11-0112` |

Every lower bound is positive, contradicting the assumed omission. The [same consequences](../half70/README.md#consequences) follow in every geometry. In particular if 420 were absent one could insert it over the intersection of 70 with this half in $R_0$, since $\operatorname{lcm}(70,4,6)=420$ and 421 is prime. This destroys all the asserted private points, preserving the six defining placements and the shared digit. Deleting a redundant 420 gives the excluded case as well.

The [projection argument](density.md) gives quantitative versions of both private-point assertions.

## Reproduction

Use the [two external paths](../choice389/README.md#replay) and run in this directory with assertions enabled. Both replays accept `--fast --paired` with the [optional accelerators](../digit210/README.md#exact-checks). The last command checks the [widths](cross.txt).

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 3
python3 -Bu check.py "$NOTE25" "$UPDATE" 3 --rows
python3 -Bu cross.py shared
~~~

The [exchanges with 30 and 60](exchange.md) give further restrictions on private points when 420 is outside region 0.
