# Private points at 112, 198 and 270

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. Use original residues throughout. Write $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively. A private point belongs to just one class of the cover. The half of 28 consists of the integers agreeing with its residue modulo 4.

Each conclusion below applies to all nine tuples under its stated conditions.

* **112.** If 336 and 448 are absent, then in **each** of $R_0$ and $R_1$ the private points of 112 occupy at least two residues modulo 64. Thus at least four residues modulo 1344 occur.
* **198.** Suppose 40 and 100 are both in the half opposite 28 and 270 lies in $R_0$. If 396 and 990 are absent, then in **each** odd residue modulo 4 the private points of 198 occupy at least two residues modulo 5. Thus at least four residues modulo 1980 occur.
* **270.** Suppose 40 and 100 are both in the half opposite 28. If 540 and 810 are absent, then in **each** odd residue modulo 4 the private points of 270 occupy at least two residues modulo 81. Thus at least four residues modulo 1620 occur.

The same bounds hold if one or both of the indicated larger moduli are present and all those present project to the same forbidden residue as described below. There are also conclusions using just one of the larger moduli.

## Allowed residues

The [comparisons in the nine tuples](README.md#conditional-theorem) force each class under its stated assumptions. They restrict its possible residues to the following sets. A forbidden residue is one outside the corresponding set.

| Modulus $m$ | Allowed residues modulo $m$ | Further restriction |
|---|---|---|
| 112 | Odd | If 40 is opposite 28, agreement with 28 modulo 4 |
| 198 | Those in $R_1$ | |
| 270 | Those in $R_0$ or $R_1$ | If 198 is absent or outside $R_1$, only $R_1$ |

For 270, when 60 is also opposite 28 and 256 is odd, the [exclusion of the key 1111](../bothD/README.md#conditional-theorem) restricts the allowed set to $R_0$. If both additional conditions for 270 apply the cover is already impossible.

For each row, changing the three moduli in the next table preserves the conditions forcing $m$ and restricting its residue. In particular the condition on 270 in the assertion for 198 uses neither 396 nor 990. The restriction on 198 used in the assertion for 270 is unchanged by moving 540 or 810. The frame, the status of 88 and all six destinations remain fixed.

## Exchanging a class with two larger moduli

Write the residue at $m$ as $a$. Project an existing class of modulus $dm$ to its residue modulo $m$. Mark the private points $a+mt$ in a grid whose rows are $t\bmod r$ and columns are $t\bmod c$.

| $m$ | $r$ | $c$ | Row modulus $rm$ | Column modulus $cm$ | Joint modulus $rcm$ |
|---|---|---|---|---|---|
| 112 | 3 | 4 | 336 | 448 | 1344 |
| 198 | 2 | 5 | 396 | 990 | 1980 |
| 270 | 2 | 3 | 540 | 810 | 1620 |

All six larger moduli are admissible since adding one gives a prime. In each grid exactly two rows can contain private points. For 112 the rows distinguish the three odd progressions modulo 6, one of which is covered by 6. For 198 and 270 they distinguish the two odd residues modulo 4. Within the class of $m$, the column is specified by the residue modulo 64, 5 or 81 respectively. Indeed the least common multiples with $m$ give just the column moduli. The two grid coordinates together specify a single residue modulo $rcm$ because $r$ and $c$ are coprime.

**One larger modulus.** If $rm$ is absent or projects to a forbidden residue, the private points must meet both available rows. If $cm$ is absent or projects to a forbidden residue, the private points must meet at least two columns. For example, when 198 is forced in $R_1$, absence of 396 or its location outside $R_1$ suffices for private points in both halves.

**Both larger moduli.** Suppose both are absent, or that all those present project to the same forbidden residue $b$. No one row together with one column covers all the marks. Indeed, put $rm$ on the proposed row of the old class and $cm$ on the proposed column. If either larger class was present, put $m$ on $b$ to cover every point of the old larger classes. Otherwise omit $m$. Each former larger class was disjoint from the old class of $m$, since $b\ne a$. Consequently all nonprivate points of that class remain covered by unchanged classes. The replacement covers every integer but has $m$ absent or forbidden. This proves the assertion. The same proof with only one larger modulus moved proves the two one-modulus assertions.

If one available row contained marks in at most one column, choose this column and the other row to cover all marks. Thus each available row contains marks in at least two columns. This gives the three lower bounds above.

## An exchange when 336 is required

Suppose the tuple is `333T` or `555T` with key `1111`. Assume 198 is absent or outside $R_1$. Then **112 has a private point in $R_1$ and differs from 42 modulo 7**.

Indeed, 112 is forced in the half of 28, so [the comparison at 336](../freeT/README.md#conditional-theorem) forces 336 in the same half in $R_1$, with a private point. The two classes are disjoint since 112 divides 336. If 112 has no private point in $R_1$, all its private points lie in $R_0$. Place 336 on the unique lift of 112 in $R_0$ and put 112 over the former 336. Every nonprivate point of the old 112 is covered by an unchanged class. The new cover keeps 112 in the required half but puts 336 in $R_0$, a contradiction. Agreement of 112 with 42 modulo 7 would cover the entire lift of 112 in $R_1$ by 42.

## Verification

The [finite check](exchange.py) verifies the prime tests, row and column parametrizations, and containment of the old lifts in their projections. Counts of original and forbidden residues include each choice of allowed set separately. The [output](exchange.txt) checks all 1,344 subsets of the three grids on the two available rows, including the empty subsets. It also checks 3,024 placements in the last exchange, allowing both choices of the half of 28 and both possible progressions for $R_1$. These checks require no certificate or external tables.

~~~sh
python3 -Bu exchange.py
~~~
