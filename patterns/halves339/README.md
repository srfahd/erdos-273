# Excluding the signature (11, 2) in configuration 339

**Fahd AfwAllah** · 26 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

**Conditional result.** Adopt the external hypotheses of [the weighted comparison](../case375/README.md#verifying-a-weighted-test), including the rank comparisons, 96 cell bounds, assignment bounds and low remainders in the [Pérez archive](https://github.com/sergiopereez/erdos-273/releases/tag/notes-1-25-v1). We have not independently derived all these inputs.

In the translated coordinates of configuration 339 the residues at 4, 6, 12, 16, 18 are 1, 1, 3, 2, 5 respectively, and the residue at 10 is even. For a covering by distinct moduli $m=p-1$, $p\ge5$ prime, **the pair at 36 and 72 cannot have the signature of $(11,2)$**. This excludes 18 pairs and permits arbitrarily large prime factors. Other signatures remain open.

## Additional information in this signature

Use the [initial constraints](../case339/README.md) and [the extension at 22](../adaptive339/README.md). In addition to 10 the residues at 22, 28, 30, 40, 42, 60 must be even. In the proposed signature, [66 and 96 must be even](../parity339/README.md), [108 must be odd](../odd108/README.md), and [28 and 60 must avoid the class at 16](../cut339/README.md). Consequently the latter two residues are both 0 modulo 4.

Each region $z=3s+j$ fixes parity $s$ and residue $j$ modulo 3. In an even region use half 0 for residues 0 modulo 4 and half 1 for residues 2 modulo 4. We need a single permutation that transports all the whole and half comparisons simultaneously.

The odd positions remaining after the first five classes have binary residue 3 modulo 4 and ternary residue 2 or 8 modulo 9. They are the two classes 11 and 35 modulo 36. Thus an odd class at 36 meeting them has residue $a$ equal to 11 or 35. An even class at 72 meeting the class at 16 has residue $b$ equal to 2 modulo 8. Each such pair has the signature of $(11,2)$ by relabeling ternary rows. Equivalently, on the even part the region containing the class at 72 loses one of the seven surviving columns in one of its three rows modulo 9. These $2\cdot9$ pairs exhaust the [count of 18](../parity339/README.md). At 108, an odd class missing the remaining odd positions could be replaced by an even class, contradicting the preceding restriction. Hence its residue is $46-a+36j$ for $j=0,1,2$.

Remove the first five classes and the three classes at 36, 72, 108. For each of the 54 possibilities, compute the profiles and remaining individual pure prices modulo 432 for the whole domain and each half. Attach these three records together at each region. The [checker](check.py) verifies agreement with the representative $(11,2,35)$ after a permutation of the three even regions, with the odd records unchanged. All half assignments and parity-wide assignments are preserved. For the representative the surviving sizes are as follows.

| Region | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| Whole | 63 | 63 | 60 | 0 | 0 | 8 |
| Half 0 in even regions | 36 | 36 | 36 | | | |
| Half 1 in even regions | 27 | 27 | 24 | | | |

In particular regions 0 and 1 still have identical records.

## Combining the tests

Apply the [domain transfer lemma](../case375/README.md#domain-transfer-lemma) on whole regions and on each even half. Each test uses constant caps at 5, 7 and 11. As in [the binary comparison](../binary339/README.md#pricing-the-low-moduli), first sum the marginal prices of each label over tests with their indicated weights. Use the actual individual pure prices on the domain of each test. A class with a factor 3 serves one region. A class prime to 3 serves one parity. Both can contribute to the corresponding whole tests. A class of binary valuation one contributes to both compatible halves. For a modulus divisible by 4 the same choice of half applies in every compatible region. Take the maximum combined price over assignments allowed at the leaf. Unlisted smooth terms use the grouped reciprocal bounds and half maximum of the same binary comparison. These prices suffice without pure intersection deductions.

Use the [shared high charges](../binary339/README.md#sharing-the-high-charges). In cell $i=(a,b,c,d,e)$ put $i_*=(1,b,c,d,e)$. The upper conditional charges before the profile and change of law are

```math
 X_{z,i},\qquad X_{z,i_*}+D_{0,z,i},\qquad X_{z,i}-D_{0,z,i}
```

for the whole, half 0 and half 1 tests. The nonnegative increments $D_0,D_1$ are nondecreasing in each rank and sum to $X_{z,i}-X_{z,i_*}$. Their entries at $b=0$ are common across the three even regions. This construction allows the charges to vary across the entire feasible region.

The certificate uses records `p` for weighted tests, `H` for shape differences and `d0`, `d1` for the two increment differences with [the same signs and normalization](../binary339/README.md#certificate). Bound each remaining coefficient of $\mu_iD_{0,z,i}$ using $0\le D_{0,z,i}\le X_{z,i}$. At $b=0$ collect the coefficients first. Additional records `W` use the [assignment bounds and two maxima](../case375/README.md#verifying-a-weighted-test) on these whole-region charges. Their stored weights are negative, representing subtraction of the left sides. The checker adds the corresponding upper bounds with positive weights. It retains rational coefficients through both maxima and pays the total error once at the largest final cell coefficient.

## Exhaustion

Split on the two halves of 40. For each, consider all three even regions at 30 up to the interchange of regions 0 and 1. At each subsequent split on an even modulus with a factor 3 the same interchange is allowed only if neither of these regions has been singled out by earlier splits. The checker tests completeness of every branching node. At each leaf the weighted demand exceeds all upper charges. The table gives normalized margins multiplied by $10^{15}$ and rounded down.

| Half of 40 | Leaves | Region tests | Assignment bounds | Minimum |
|---|---:|---:|---:|---:|
| 0 | 21 | 2259 | 20 | 26618785965 |
| 1 | 17 | 1775 | 18 | 1632846270 |

This gives the contradiction in both cases.

## Replay

Prepare NOTE25 as in the [375 calculation](../case375/README.md#replay). In this directory run

~~~sh
python3 -B check.py "$NOTE25" --fast
~~~

See [the replay](replay.txt). Omit the flag for slower pure Python low prices. The optional [search](search.py) uses the [priorities dependencies](../priorities/README.md#replay) and a [starting list](seed.json.gz) of candidate masks and ordered tests. For example, to search the branch with half 0 at 40 and region 0 at both 30 and 42, run

~~~sh
c++ -O3 -std=c++17 -fPIC -shared ../priorities/quick.cpp -o ../priorities/quick.so
python3 -Bu search.py "$NOTE25" /tmp/branch.json.gz 0 30=0 42=0
~~~

The search uses floating point, and the resulting orders and tree may depend on the starting list, iteration limits and solver. The proof uses only the integer and rational replay of the supplied certificate.

## Cross-checks

[The geometry audit](geometry.py) counts row widths and maximal counts in residue classes modulo the gcd of each pure modulus with 432. [The second calculation](audit.py) shares the released low price routine and enumerates assignments modulo 12. It uses $D_1$ as the independent increment. It computes the original margin after the change of variables, then checks a second bound from $0\le D_{1,z,i}\le X_{z,i}-X_{z,i_*}$. The first value must agree exactly with the verifier and the second must be at least as large. See [the geometry output](geometry.txt) and [the paired margins](audit.txt).

~~~sh
python3 -B geometry.py "$NOTE25" --fast
python3 -B audit.py "$NOTE25" --fast
~~~
