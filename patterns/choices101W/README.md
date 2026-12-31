# Seven candidate digit triples in orientation 101

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the twelve-pair frame and external estimates of the agreement theorem](../agree101W/README.md#conditional-theorem). Take word `0100100`, geometry `555T`, orientation `101`, with 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42 modulo 6. Write $d_m$ for the residue of the class at modulus $m$ reduced modulo 5. Use $A,B$ for the [witness sets](../liftR1/README.md#two-tests-on-the-same-grid) in the two regions, with 40 on quarter 1.

The digits of 10, 30, 60 and 150 are pairwise distinct. Let $W=d_{60}$, $F=d_{150}$ and let $U$ be the fifth digit. Write $G=d_{70}=d_{210}$. **Every triple $(G,d_{40},d_{100})$ must be among the following seven. If 1 is missing from $A$, just four remain.**

| $G$ | $d_{40}$ | $d_{100}$ | Restriction on $A$ |
|---|---|---|---|
| F | U | F | contains 1 |
| F | U | W | either |
| F | W | F | contains 1 |
| F | W | U | either |
| U | F | W | misses 1 |
| U | W | F | either |
| U | W | U | contains 1 |

These are necessary conditions. The table makes no claim that any row is realized by a covering.

## Proof

By [the three-quarter theorem](../closeCross/README.md), $A$ meets both halves and if it misses 1 then $A$ is `023` and $B$ is `0123`. On an even quarter in $A$, the rows of 10, 30 and 60 and the lift at 150 [have private points on a single fibre](../liftR1/README.md#private-columns-in-the-progression-of-30), proving the four distinctions. By [a witness in the other half](../close111/README.md), 100 avoids the digits of 10 and 30 and has a different lift modulo 25 from 150.

By [agreement](../agree101W/README.md) and [the exclusion of the digit of 60](../left60W/README.md), $G$ is F or U and differs from the digit of 40. By [privacy of 40](../spot40/README.md) and [the distinction from 100](../cross40W/README.md), $d_{40}$ avoids $d_{10},d_{30},d_{100}$. Thus for each $G$ there are two choices of $d_{40}$ and two of $d_{100}$. If $d_{40}=F$, then 40 covers 150 on quarter 1, so $A$ misses 1. Whenever $A$ misses 1, [the double lift comparison](../end100W/README.md) gives $d_{100}\ne G$. These implications remove the triple U,F,U and give the last column.

## Additional consequences

* In the four rows with $G=F$, [270 occurs in one of the two regions with a private point](../gap150W/README.md). If 250 is absent or even, [eight more placements hold](../same150W/README.md#two-more-placements).
* In the row U,F,W, [270 lies in region 0](../right150W/README.md) and [has digit U](../left150W/README.md). Also [336 lies on the half of 28 in region 1, with 378 in that region](../ninth150W/README.md). We have [112 odd and 396 in region 1](../more150W/README.md), and [240 in region 0](../zone240W/README.md).

The [elementary check](check.py) enumerates the five digits in all 120 orders and all first witness sets of size at least three. Counts in the [transcript](check.txt) describe the stated digit restrictions only. The linked verifiers establish their premises.

~~~sh
python3 -B check.py | diff -u check.txt -
~~~

## Six surviving triples

The seven-row table above is an intermediate step used in the proof of [the distinction between 40 and 150](../end240W/README.md). Applying that result afterwards removes UFW. Thus **FUF, FUW, FWF, FWU, UWF and UWU** remain under the same hypotheses. The following refinements use additional comparisons.

* If $1\notin A$, only FUW, FWU and UWF remain. If 270 lies in region 0 then [its digit is F or U](../omit60W/README.md).
* If $G=F$, [250 and 270 have odd residues and private points](../odd250W/README.md). When also $d_{100}=F$ and 270 is in region 1, [88 avoids the quarter of 40 and six further placements hold](../pair150W/README.md).
* If $A$ is proper and $d_{100}=G$, [270 lies in region 0](../proper100W/README.md). Apply the [six placements](../more100W/README.md), the [placement of 198](../place100W/README.md) and [the fifth digit theorem](../spare100W/README.md). Then $d_{40}=W$, $d_{270}=U$ and only FWF and UWU remain. The seven quarter pairs and five pairs for 378 and 198 give [35 relative placements](../place100W/README.md#representatives) for each row.

[The experimental screen](../rank100W/README.md) starts from this last implication. No result of that screen is used to prove the digit restrictions.

## When the first witness set is proper and 100 uses the common digit

Under this additional hypothesis [UWU is excluded](../endUWU/README.md#exclusion-of-uwu-with-a-proper-first-witness-set), leaving **FWF**. In that case [420 lies on the half of 28](../halfFWF/README.md) and [88 lies in quarter 3](../quarterFWF/README.md). The [remaining 20 tags](../quarterFWF/orbits.txt) use both choices of region for 420. None of these further restrictions is asserted here for a full first witness set.
