# Private points of 198 in the two parity cases

Assume [the frame and estimates for the odd class at 250](../endD/README.md#conditional-theorem). Suppose **at least one of the classes at 112 and 270 has even residue**. Then 198 lies in the progression $R_1$ of 42 and has a private point, by [the result for even 112](../even112DV/README.md) or [the result for even 270](README.md). In fact the two even-residue cases are disjoint, since the former forces 270 into a large progression.

Let $N>198$ be any admissible multiple of 198. If the class at $N$ is absent or lies outside $R_1$, **the private points of 198 occupy at least two residues modulo $N$**.

Indeed, suppose that they all lie in a single lift modulo $N$. Put $N$ on that lift. If there was an old class at $N$, replace 198 by its projection modulo 198. Otherwise remove 198. The old class at $N$, when present, is disjoint from the old class at 198 since they lie in different progressions modulo 6. Every nonprivate point of the old class at 198 is therefore still covered by an unchanged class. The new class at $N$ covers all the private points and any old class at $N$ is covered by the new 198. The frame, word, geometry, orientation, the placements of 150 and 210 and the parity assumption on 112 or 270 are unchanged. The new cover has either no 198 or a class at 198 outside $R_1$, a contradiction.

In particular, when 396 is absent or outside $R_1$, 198 has private points in both halves modulo 4. When 990 is absent or outside $R_1$, 198 has private points with different residues modulo 5. These are the two- and five-fold lifts, since $396=2\cdot198$ and $990=5\cdot198$.

## Several lifts at once

More generally take $k\ge1$ distinct admissible proper multiples $N_1,\ldots,N_k$ of 198. Suppose that all the classes among these labels that are present project modulo 198 to a single common class outside $R_1$, or that they are all absent. Write $L=\operatorname{lcm}(N_1,\ldots,N_k)$. Then **the private points of 198 occupy at least $k+1$ residues modulo $L$**.

Otherwise assign each occupied residue to a different one of the $k$ labels. Put each assigned class on the projection of that residue to its own modulus and discard any unassigned labels among the $k$. Projecting covers the entire assigned residue modulo $L$. Move 198 to the common exterior projection if there was any such class, and delete 198 if none was present. The old classes removed at the $k$ labels were disjoint from the old 198, so all its nonprivate points are covered by unchanged classes. The common projection covers all the removed exterior classes. Neither 198 nor a proper multiple of it determines the frame, word, geometry or orientation, and none is 112, 150, 210 or 270. This gives the same contradiction as before.
