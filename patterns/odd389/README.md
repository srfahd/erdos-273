# An odd gap after deleting just 28 and 40

**Fahd AfwAllah** · 28 December 2026 · [Attribution](../../README.md#attribution-and-review-status)

## Theorem

Use the following six initial classes in Erdős problem 273.

```math
 (a_4,a_6,a_{12},a_{16},a_{18})=(0,1,2,2,0),\qquad a_{10}\equiv1\pmod2.
```

Assume the comparison and cell bounds specified in [the eight-pair calculation](../choice389/README.md), including the ordinary ridge-four bounds of [Pérez's 27 December release](https://github.com/sergiopereez/erdos-273/releases/tag/partial-2026-12-27). These estimates are external hypotheses.

**In any such finite cover with distinct allowed moduli, deleting the classes at 28 and 40, whenever present, leaves an odd integer uncovered.** In particular one of these two moduli must be present with a residue of the same parity as 10. There are no assumptions about 36, 72, 22 or 30, and no bound on the largest modulus. The result concerns this frame of case 389. It does not exclude it.

## Proof by parity of the class at 36

If the conclusion fails, keep every even class among 28 and 40. Replace any odd ones by even classes and adjoin an even class at any missing one of these two labels. This preserves every even integer's coverage, since every modulus is even. By hypothesis all odd integers are already covered by the untouched family. Thus it suffices to exclude a completion with 28 and 40 both even.

An absent 36 may be inserted with even residue. For even 36, [the eight comparisons and the transfer to all 1296 pairs](../choice389/README.md#extension-to-all-1296-pairs-with-even-36) give the contradiction. That part uses 23 leaves and 945 regional tests.

For odd 36 we may take $a_{36}=3$. Indeed a class with residue 1 modulo 6 is contained in the prescribed class at 6 and can be moved to 3. Otherwise on the odd integers permute the first ternary digit, fixing 1, to put the class at 36 in digit 0. Permute the next ternary digit to give it residue 3 modulo 9. On the odd binary branch choose the second bit so that its binary residue is 3 modulo 4. Keep all other prime coordinates and the higher digits unchanged. These are digit permutations respecting congruences at every depth. They are allowed to depend on parity because every modulus specifies parity. They preserve the even data, the class at 6 and the odd parity at 10. This proves the claimed normalization.

Delete the five prescribed classes on the binary and ternary coordinates and the class at 36. **Keep 72 as a freely assignable pure label**, including its price exactly once. Translate by one and interchange ternary digits 0 and 1 on the now odd numbers as in the [preceding calculation](../choice389/README.md#statement-and-domain). In these new coordinates 10 is even, 28 and 40 are odd, and the free counts in the six regions $3(x\bmod2)+(x\bmod3)$ modulo 144 are

```math
 (24,20,0,6,0,9).
```

The class at 30 may occupy any of the four live regions. Any missing label can be inserted. A label in an empty region may be moved since it meets no free point. For 30 in region 0, split further on the four choices at 42. For the prefix 01 split once more on 66. There is **no** interchangeability assumption for the 24 and 20 positions. The ten paths are `00, 010, 011, 013, 015, 03, 05, 1, 3, 5`. They partition the 64 triples of choices.

Use the same whole-region inequalities as in the even-36 calculation. They use 34 pure and 517 other listed labels here. For the ordinary cell allowance take the early table and ridge-four outer table with its localized error profile and 64 common error units. The [certificate](cert.json.gz) has only nonnegative test weights and nonnegative multiples of shape differences. The 602 tests and 1167 shape terms have a positive normalized margin on every path. The smallest is on 011, at least $1101228754/10^{15}$. This contradicts necessary coverage and proves the theorem.

## If neither class has an odd private point

Call a point private to a class within a family if it belongs to that class alone. Suppose neither 28 nor 40 has an odd private point in the original cover. Let $D$ be the family after both are deleted. By the theorem its set of odd gaps is nonempty. Every such gap must belong to both deleted classes. Thus both are odd, $D$ covers all even integers and its gaps lie in a **single odd class $h$ modulo 280**, the least common multiple of 28 and 40.

Under this additional supposition, **10, 70 and 280 are all present with odd residues, each with a private point in $D$**. The integers 71 and 281 are prime, so either of the latter two labels can be used if missing.

* If 70 or 280 is absent, give it the class of $h$ reduced to that modulus. This fills the gaps without 28 or 40, contradicting the theorem.
* If 280 is even, move it to $h$ and cover its old class by an even class at 28. If 70 is even, move it to $h$ modulo 70. Its old positions divisible by 4 are covered by the prescribed class at 4. Its remaining positions have residue 2 modulo 4 and a single residue modulo 7, so one even class at 28 covers them. Both constructions give covers with no odd class at 28 or 40.
* Now if one of 10, 70 and 280 has no private point in $D$, its deletion from $D$ changes no covered position. Put it at $h$ reduced to that modulus instead. This preserves the parity condition at 10, fills all gaps and again contradicts the theorem.

Consequently $h,a_{70},a_{280}$ are pairwise distinct modulo 70 and all three avoid $a_{10}$ modulo 10. Equality of one of the classes with the gap address would cover the gap. Equality between the two class addresses modulo 70 would make 280 redundant in $D$, and agreement with 10 would give containment. The private-point conclusion for $D$ does not assert privateness in the original cover.

### Five additional labels

Still suppose neither 28 nor 40 has an odd private point. The gaps in $D$ lie in $h$ modulo 280 and avoid residue 1 modulo 3 by the fixed class at 6. Thus at most two classes modulo 840 contain gaps. Consider the five labels

```math
 30,\quad42,\quad60,\quad210,\quad420.
```

All divide 840 and their successors are prime. No two of these labels can be removed from $D$ without changing its union, counting absence as a free removal. Otherwise we could reassign them to cover both possible gap classes and obtain a cover still lacking 28 and 40. Hence at least four of the five occur. If one is absent, each of the other four has a private point in $D$.

Even when all five occur, **at least three have private points in $D$**. Suppose three distinct labels lack a private point. Two belong to the same divisibility chain in the partition $30\mid60\mid420$ and $42\mid210$. If their classes are disjoint, both can be removed together since each is covered entirely by other classes outside the pair. Otherwise one class is contained in the other. First remove the third label, which is redundant. Then remove the contained class while keeping the containing class. In either case two labels have become available, a contradiction.

## Reproduction

Set NOTE25 and UPDATE as in [the eight-pair replay](../choice389/README.md#replay). In addition to those checks, run here

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" --fast
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 4
~~~

Compare [replay.txt](replay.txt) and [confirm.txt](confirm.txt). The [first checker](check.py) uses the Note 25 price code. Omit `--fast` for its Python implementation. The [second](confirm.py) checks all 64 triples against the path list and uses the independent [whole-region calculation](../choice389/confirm.py). It reads the tables as data and retains rational high coefficients. Both methods agree on the smallest margin. Some other floors differ by one unit of $10^{-15}$ because of directed rounding.

The optional [search](search.py) uses the [priorities dependencies](../priorities/README.md#replay). The first run left prefix 01 unresolved. Starting again there and splitting on 66 yielded the four certificates with this prefix. The search uses floating point. Any new proposals require their own exact verification.

~~~sh
python3 -Bu search.py "$NOTE25" /tmp/new-odd389.json.gz "$UPDATE"
~~~
