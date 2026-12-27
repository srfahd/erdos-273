# Two geometric checks for the 339 comparisons

These checks concern [the narrow row at 60](../cut60/README.md) and [the reduced domain at (11,0)](../domain110/README.md). They use the loss and rank arguments in the [reconstruction](README.md) and do not assume that a positive numerical margin certifies its own geometric hypotheses. They do not recheck every weighted inequality or derive the external high estimates.

## The fraction in the narrow row

Take $a_{36}=0\bmod 4$ and odd $a_{72}$ meeting the set left by the prescribed classes at 4, 6, 12, 16, 18. There are nine choices at 36 and four at 72. Within each even region, coordinates are binary columns modulo 16 and ternary rows modulo 9. There are three rows. The class at 16 removes column 2. In the region containing the class at 36, that class removes the four columns $0,4,8,12$ in one row. Other rows are unaffected.

Suppose $a_{60}=2\bmod 4$. Throughout its region the remaining binary addresses for 60 are exactly $6,10,14$. For the compression of the low charge we can treat this set as one event of uniform binary length $3/16$. The three columns have the same requirements on all other coordinates. The initial-interval argument uses only an upper bound on the measure of each event and increasing differences, so the set need not be a single binary residue. Here we rely on the increasing-differences argument for [the varying caps at 7 and 11](../adaptive339/README.md) when these caps are used. The class at 60 never changes a cap.

After compression the active event is $x<3$ on columns numbered from zero. At binary rank 2 its active and inactive columns are 2 and 3. Fix a sublist of labels including 60, and fix all ranks other than the two coordinates being compressed. Within a fixed pair of binary and ternary ranks the remaining activities and caps do not depend on the exact positions in the rank rectangle. Let $L_1,L_0$ be the two charges with and without 60 there. Monotonicity gives $L_1\ge L_0$. With active fraction $q$ the mean charge is $qL_1+(1-q)L_0$. Without 60 these two charges coincide.

The ordinary sorted row widths are $7,7,7$. At rank 2 in the binary coordinate this gives $q=1/2$ at every ternary rank encountered. In the special region the widths are $7,7,3$. At exact ternary rank 1, corresponding to rows 1 and 2, the available pairs $(x,y)$ with binary rank 2 are $(2,1),(3,1),(2,2)$. Thus $q=2/3$. For ternary ranks at least 2 one is inside row 0. Both columns occur on every finer strip there and $q=1/2$.

Consequently $2/3$ is a valid uniform upper coefficient in the special region, and $1/2$ suffices in the other two. Indeed at binary rank 2 the depth-2 event $x<4$ is always active and the depth-3 event $x<2$ is always inactive. At every other binary rank these two events agree with each other and with $x<3$. Apply the resulting convex combination **to the charges of each sublist first**. Each of the two depth calculations then admits its own ordered upper bound, which can be combined with the same coefficients and rounded up. This argument makes no assertion that increasing a label's active fraction increases every individual marginal price.

## Common high charges on the reduced domain

Consider the [assignments at (11,0)](../domain110/README.md). For region 0, on the grid modulo $256\cdot243$, first choose 50 surviving rows outside the ternary address of 72, then 27 more surviving rows. Both halves use exactly this choice. This is possible for all assignments of 162 and 486, which remove at most four rows. In half 0 deleting 192 leaves 60 columns, of which at least 28 avoid the binary address of 72. In half 1 deleting 16, 96, 256 and 768 leaves at least 38 columns throughout. Choose the columns in half 0 for the 27 narrower rows as a subset of those for the other 50. The resulting sorted widths are $60,28$ with multiplicities $50,27$ in half 0, constant 38 in half 1 and $98,66$ with the same multiplicities in their union. The calculation uses separate pure maxima on the larger domain as explained in the linked proof.

For each of the three tests compress on its own domain. The rank diagram is determined by the sorted widths. These three compressions need not give the same physical preimage to a given point in rank space. To see why they can nonetheless use common high charges, fix the actual cover, a region and a later prime. Give every label a threshold on each earlier rank determined by its exponent. Compatibility with the region and with a half is tested **before** compression. Each binary restriction has uniform length $2^{-a}$ in the full coordinate for exponent $a$. Restriction to a selected row or half can only shorten it. The upper event uses that same threshold $a$ in all tests in which the class participates. The same holds for ternary restrictions. In particular these thresholds do not depend on which columns were retained.

With the reference law, use one joint rank sample for the compatible classes. At that sample let $A$ be the active sum from classes of binary valuation one and $B_u$ the active sum from classes in half $u$ with higher valuation. For the increasing convex loss $h$ the whole test uses $h(A+B_0+B_1)$. The half tests use $h(A+B_u)$. The choice of domain affects the indicator of the rank diagram multiplying the loss, and does not change $A,B_0,B_1$. Changing the three low caps affects the likelihood ratios of the reference cells. Thus the differences

```math
h(A+B_0)-h(A),\qquad h(A+B_0+B_1)-h(A+B_0)
```

work simultaneously for both halves and their union. The second dominates $h(A+B_1)-h(A)$ by convexity. Taking conditional means gives the same common variables as in the reconstruction. A separate set of variables may be used for a different cover or leaf.

There is one change to the profile calculation in the reconstruction. Refine the binary rank through 8 and the ternary rank through 5, truncating only there. These rectangles have boundaries at every possible change of the active thresholds through those depths. Within the final strips the selected diagram is constant on every elementary grid square. Its fraction inside each refined rank rectangle is unchanged on further rank refinement of the terminal strips. Therefore the maximum of these fractions over all refinements of a coarse cell bounds its contribution for any nonnegative charge depending on the finer ranks. This is why the profile can use an upper fraction instead of assuming independence between charge and membership. In particular every half has zero fraction at binary rank 1.

## Independent finite check

From this directory run

~~~sh
python3 -B geometry.py
~~~

The [program](geometry.py) uses the standard library only. It checks the 36 pairs and the active fractions, enumerates the projected removals in the reduced domain and reports the 12 upper fractions for each type of test in lexicographic order of the two coarse ranks. Regions 1 and 2 have identical widths. See [the recorded output](geometry.txt).
