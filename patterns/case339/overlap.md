# An exact overlap cost for twelve classes

**Fahd AfwAllah** · 25 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

The [comment by ideal_ombrer on the original forum](https://www.erdosproblems.com/forum/thread/273) discusses how far the sum of reciprocals in a covering must exceed one. Here is a local answer with an elementary proof. The result about these twelve classes is independent of the external numerical inputs.

Take one residue class for each of $4,6,10,12,16,18,22,28,30,40,42,60$. Suppose

```math
(a_4,a_6,a_{12},a_{16},a_{18})=(1,1,3,2,5)
```

and all seven remaining residues are even. **At least 15170 of the 55440 positions are uncovered. The bound is sharp.** Thus any covering containing these classes must satisfy

```math
\sum_m\frac1m\ge \frac{49787+15170}{55440}=\frac{64957}{55440}.
```

Indeed the first numerator is the reciprocal sum of the twelve moduli scaled by 55440. The remaining classes must have combined density at least that of the gaps, even if the full period is larger. The [root](README.md) and [adaptive](../adaptive339/README.md) theorems make this applicable to configuration 339 conditional on the stated inputs.

## Counting the gaps

Work first modulo 720. After the five displayed classes and the even class at 10 there are 40 odd gaps and 252 even gaps. On the odd side, each of the 8 initial gaps modulo 144 has five lifts. On the even side the class at 16 removes one binary address out of eight, and 10 removes one fifth of every remaining row since the moduli 4, 6 and 16 carry no factor 5. The two even rows 0 and 2 modulo 4 have 144 and 108 gaps respectively. Each even row modulo 6 has 84.

Add 30, 40 and 60, in that order. Write $21-x,18-y,12-z$ for their respective numbers of new hits. All three losses are nonnegative. In fact 30 has 24 positions, three of which meet 16 by the Chinese remainder theorem. The other classes have 18 and 12 positions altogether. There remain $H=201+x+y+z$ even gaps. Denote the largest even row counts of these gaps modulo 4 and 6 by $h_4,h_6$.

* Among the new hits of 30, at most nine lie in row 2 modulo 4. Of its twelve positions in that row, three meet 16. Thus at least $12-x$ new hits lie in row 0. The class at 60 adds at least $12-4z$ hits to row 0. This is immediate if it lies there. In row 2 it would meet 16 in three positions, giving $z\ge3$. Consequently row 0 has at most $120+x+4z$ gaps, while row 2 has at most 108.
* The 18 positions of 40 split equally among the three even rows modulo 6. In each row at least $6-y$ are new hits. Hence $h_6\le78+y$.

Lift to $5040=720\cdot7$. The class at 28 meets at most $h_4$ even gaps and that at 42 at most $h_6$. Each selects one column modulo 7. The number of surviving even positions is at least

```math
7H-h_4-h_6\ge1209+6x+6y+3z\ge1209.
```

Lastly lift by 11. The class at 22 removes exactly one lift of each even gap and no odd lift. This leaves at least $10\cdot1209+77\cdot40=15170$ gaps.

## Equality and the two further classes

Here is one equality case with the two optional classes in the last columns.

| Modulus | 4 | 6 | 10 | 12 | 16 | 18 | 22 | 28 | 30 | 40 | 42 | 60 | 36 | 72 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Residue | 1 | 1 | 0 | 3 | 2 | 5 | 0 | 0 | 6 | 22 | 22 | 48 | 11 | 35 |

The four classes with a factor 5 have distinct digits modulo 5. The projections of 30 and 60 both lie in row 0 modulo 6, and the class at 40 avoids 16. We get $H=201,h_4=120,h_6=78$. The two classes with a factor 7 attain those maxima on different columns. Adding the two odd classes at 36 and 72 fills another $1540+770$ previously free positions. Thus the sharp bound for the fourteen classes with these initial restrictions is $12860$ gaps by the union bound. The reciprocal excess stays the same.

For a separate check, run `python3 -B overlap.py` here. For each of the 373 remaining pairs it computes the minimum gap count for these fourteen moduli. Over a fixed residue modulo 144, classes involving 5 restrict exactly one digit modulo 5 when their binary and ternary projections match. Giving them distinct digits minimizes the gaps simultaneously on every such fibre. This works independently for 7 and 11. The program enumerates the projections for 30, 40 and 60. The two choices of rows for 28 and 42 can then be optimized separately since they delete different columns. The [distribution](overlap.txt) attains 12860 only on the four odd-odd pairs. This is an extremum for the stated classes alone.

## A weaker consequence for every cover under Note 18

If the six moduli $4,6,10,12,16,18$ are present, their density sum is $517/720$ and they leave [at least 247 gaps](../README.md#relation-to-sergio-perezs-submission) modulo 720. Thus $\sum_m1/m\ge764/720=191/180$. Applying this to every covering requires the necessity result of [Pérez, Note 18](https://github.com/sergiopereez/erdos-273/blob/ff658dfaf78d287990fbaa31e8f9812d2f5d7bf0/notes/18-eighteen.pdf). Inserting missing classes could increase the reciprocal sum and would not justify this inference.
