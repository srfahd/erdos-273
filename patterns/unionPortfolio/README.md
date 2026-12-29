# A common digit of 70 and 210 in nineteen full geometries

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) and word `0101100`. In all nineteen [geometries](../loss0100/README.md#geometry) with 81 full rows in each large region, **the residues of 70 and 210 must agree modulo 5 and differ modulo 7.** These are the four suffixes `B,D,O,T` for each of `333,335,553,555`, together with `35X,53X,LSX`.

## Proof

Write $R_0,R_1$ for the original progressions modulo 6 containing the classes at 30 and 42, respectively. [70 has private points in both](../trace70allL/README.md) and [210 has a private point in $R_1$](../finish210L/README.md). Their residues differ modulo 70 by containment, and both differ from 10 modulo 5. Suppose the digits of 70 and 210 at 5 are distinct.

Apply the [argument for `555T`](../unionR1L/README.md#locations) afresh in each geometry. The word, [parity of 100](../odd100L/README.md) and [location of 150](../loc150allL/README.md) give exactly the same required projections in the [transformed regions](../routes389/README.md#proof). Charge 10, 22, 28, 40, 70, 88 and 100 on both large regions, 30 and 150 in region 0, and 42, 60, 66 and 210 in region 1.

Normalize 28 to even $q$, 40 to quarter $s=0,1$, and take halves $h,p$ for 60 and 100. Keep seven orientations $shp$ unchanged. Split `111` into A with 250 on the small parity and B–E with 250 on the large parity. In B, 126 is outside region 1. In C, 126 is in region 1 and 198 outside. In D and E both are in region 1, in equal or different thirds respectively. A missing label may be assigned to a small region. The physical calculation uses third 0 for 126 in C–E and thirds 0 and 1 for 198 in D and E respectively. For mixed charges of 126 and 198 only the region restriction is retained.

The [physical bounds](../unionR1L/README.md#physical-bounds) use the same eighths and ninths in both large regions. In that notation set $U=1-H_5(a)$, $v=\gamma_5/5$, $T=\min(U,2v)$. At most two available digits lie outside the compulsory event, the digit of 70 in region 0 or the two digits of 70 and 210 in region 1. This gives the high and pure correction $`(U-T)(V-V')`$. In region 1 the event itself also has mass at most $T$. Thus the [mixed term at rank zero](../unionR1L/README.md#union-in-region-1) is bounded by

$$
(U-T)C+(T-v)C^+ .
$$

Here $C$ is the pair loss for the labels prime to 5 and $C^+$ includes one more condition of length $1/7$ at 7. The sorting and telescoping argument uses only the full large regions and these locations. Use ordinary mixed prices in region 0.

Keep the [specified row and column deletions](../loss0100/README.md#geometry) and ordinary prices on each actual small region. In `LSX` restrict 108 to regions 0 and 1 and 162 to 3 and 5. For a first digit $z$ and suffix B or O restrict 96 or 192 respectively to regions $0,1,z$. In D keep 256 on the large parity. Labels used in the deletions are omitted from the list of remaining charges.

## Exact checks

The [verifier](check.py) selects weights by `source(tag,cut)`. Every comparison uses the actual geometry for the masses, address maxima, spending on both small regions and all remaining charges. The weighting file can consequently be shared between geometries even when the remaining labels differ. The [geometry and symmetry check](symmetry.py) enumerates all 2,048 nominal choices of the six geometry labels. Of these, 896 give the full geometries here. It also checks 24 permutations of the binary and ternary coordinates against all even divisors of 144. The [audit](audit.txt) enumerates 2,304 nominal placements, checks 124,488 projections and recomputes 139,230 physical entries. The 87 files contain 6,316 regional tests, 9,762 shape inequalities, 12,917 increment inequalities and 8,104 signed coefficients.

Using only the twelve `555D` files gives all twelve positive comparisons on `553D,553T,555D,555T`, eleven on `555O`, ten on `553O`, three on `555B`, two on `553B` and none on the other eleven geometries. Nonpositive floors only indicate insufficient weights. With the full selection all **228** comparisons are positive, using 18,176 regional tests with multiplicity. The smallest normalized floors in units of $10^{-15}$ are **359583439** and **359583442** in the [fast](fast.txt) and [signed](signed.txt) runs, both for `101` in `335B`. A cover requires a nonpositive comparison, so the two digits agree modulo 5. Since the residues agree in parity and differ modulo 70, they differ modulo 7.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay). In this directory run with assertions enabled.

~~~sh
python3 -B symmetry.py | diff -u symmetry.txt -
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~

To repeat the comparison with only the `555D` weights, run the optional diagnostic.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" --reuse | diff -u "reuse-$mode.txt" -
done
~~~
