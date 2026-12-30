# Simultaneous placements for a proper first witness set in 111

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame for the twelve pairs represented by (10,6)](../trim88/README.md#conditional-theorem) and [the external estimates of Sergio Pérez](../high389/README.md). Work in word `0100100`, [geometry `555T`](../loss0100/README.md#geometry), orientation `111`. Let 150 lie in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. Suppose the first set $A$ of [witnessing quarters](../liftR1/README.md#two-tests-on-the-same-grid) is proper.

**All eight [placement conditions](../batch111/README.md#conditional-theorem) hold simultaneously.** More precisely, writing $a_m$ for the original residue at modulus $m$, the following are necessary.

| Labels | Placement |
|---|---|
|112, 280, 336|All agree with 28 modulo 4|
|250|Odd|
|240, 270, 336, 420, 600|Each lies in one of $R_0,R_1$|
|198, 330, 378, 396, 462|Each has a private point in $R_1$|
|70, 210|Both agree with 60 modulo 5|

In addition,

* if 420 is in $R_0$, it agrees with 28 modulo 4,
* if 600 is in $R_1$, it agrees with 100 modulo 4 and differs from 100 modulo 25,
* if 270 is in $R_0$ and 420 is in $R_1$ on the half of 28, then $a_{420}\not\equiv a_{60}\pmod5$.

A private point is an integer covered by that class alone. All listed classes must be present. Both remaining choices of a proper $A$ are still open. The case of full $A$ is outside this theorem.

## Proof and dependencies

The [earlier exclusion](../locate270T/README.md#conditional-theorem) and the [size bounds](../closeCross/README.md) put quarter 1 of 40 in $A$, which misses exactly one other quarter. The second set is full. Transporting all positions in the exchange of quarters 0 and 2 gives the [seven domains](../batch111/README.md#seven-domains) of $A$ and the quarter of 88. Here `012` misses quarter 3, with three possible representatives for 88. For `013` the missing quarter is even and there are four possible positions of 88.

1. Begin with [420 in the two regions](../full420/README.md), the [earlier pair comparisons](../batch111/README.md#nine-exclusions) and the [new restrictions on pairs](../joint111/README.md). In particular 330 occurs in one of the two regions.
2. First establish [odd 280](../place280V/README.md) and [odd 250](../place250V/README.md). The [placement of 270](../proper270T/README.md) follows separately from the earlier pair comparisons. The overlaps on the ninth of 270 put [240](../place240V/README.md) in one of the two regions, [378](../place378V/README.md) in region 1 and [336](../place336V/README.md) in one of the two regions.
3. The [placement of 330](../place330V/README.md) in region 1 uses no assumption on 600. This yields [odd 112](../place112V/README.md), then [198 in region 1](../place198V/README.md). The [digit comparison](../finish100V/README.md) gives $a_{70}\equiv a_{210}\equiv a_{60}\pmod5$, still without fixing 600.
4. Now 600 must be in one of the regions, by the cases of 270 [with 30](../low600V/README.md) and [with 42](../right600V/README.md). There is also a [shorter check for 330](../pair600V/README.md) under the exterior hypothesis on 600. This completes the eight conditions.
5. For 270 with 30 apply the half restrictions at [112 and 280](../leftHalfV/README.md) and [420](../cross420V/README.md), then the [private points at 396 and 462](../leftPairV/README.md). For 270 with 42 use [the five comparisons](../rightHalfV/README.md).
6. The half restrictions for 336 and 600 follow for 270 [with 30](../left336V/README.md) and [with 42](../alignRightV/README.md). The half of 40 is also that of 100. If 600 in region 1 agreed with 100 modulo 25, the class of 100 would contain it, contrary to [privacy at 600](../locate270T/quarter.md#consequences-for-additional-moduli). Finally, [grouping three marks](../triple420V/README.md) excludes the indicated digit at 420.

## Counting the remaining address groups

In the [fourteen-label product](../batch111/README.md#screening-the-product) the placements give at most **4,032** tuples across the seven domains. In the transformed coordinates of that product the choices are as follows.

| Labels | Address groups |
|---|---|
|112, 280|Quarters `0` or `2`|
|180|Region `0`, region `1` or exterior `*`|
|198, 330, 378, 396, 462|Region `1`|
|240, 270, 336, 600|Region `0` or `1`|
|250|Parity `0`|
|420|Region and half `00`, `10` or `11`|

Thus the bound is $7\cdot 2^2\cdot3\cdot2^4\cdot3=4032$. The [enumeration](residual.py) checks that each of these tuples survives the 63 lists of the [two previous screens](../joint111/README.md#counts-for-this-choice-of-lists). These tuples are only symbolic groups. The product does not record such data as the half of 336, the half of 600 or the digits modulo 5. There is no claim of realizability or of a matching lower bound on the number of coverings.

For each fixed list in each domain, maximize each of the fourteen gains separately and add the maxima to the base. This gives the exact maximum score of this list over the displayed product, since its summands depend on distinct coordinates. The largest of these maxima is $-118931684591$ in units of $10^{-15}$. A positive score would be needed. Thus evaluating the same 63 lists again, even over the full restricted product, cannot yield another exclusion.

For [one finer configuration](../closePilotV/README.md) with 270 in the progression of 30, the locations of 352 and 400 give an exclusion in 25 comparisons. Its hypotheses specify only part of a single tuple, so this does not remove a whole tuple from the count. The proof of the placements above does not depend on these 25 comparisons.

A [further comparison at 180](../half180V/README.md) shows that 180 occurs and, in region 0, agrees with 28 modulo 4. The table above groups the two halves of 180 together and its exterior group includes actual exterior placements. The upper bound therefore stays the same. [Three numerical tests](../frontierV/README.md) record an unresolved example with 270 in the progression of 42.

## Reproduction

The [summary](check.txt) separates the 189 direct comparisons for the pair restrictions from 556 further comparisons. It counts 18,310 and 49,268 regional tests respectively, with repetitions when using one list against several restrictions. No GPU or optimizer is required. The source tables and individual audit instructions are linked above. The replay covers the new tables in this section. The hypotheses and earlier results have their own verifiers.

Follow [the input and build instructions](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
python3 -B residual.py | diff -u residual.txt -
python3 -B replay.py | diff -u check.txt -
python3 -B replay.py --parallel 4 --full "$NOTE25" "$UPDATE"
~~~

The first two commands use only local data. The last recomputes both arithmetic modes and the audits and checks the transcripts byte for byte. It should end with `PASS 70 transcripts`.
