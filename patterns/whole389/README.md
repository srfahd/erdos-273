# A private point at 22 when 30 and 42 agree

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

[Four further comparisons](#adaptive-choice-of-caps) below force both 22 and 66 and reduce the branch to five words.

## Conditional theorem

Assume [the same hypotheses and the same twelve pairs](../routes389/README.md#conditional-theorem) as in the previous whole-region argument, including the combined high estimates and the parity theorem. Work in case 389. The classes at 30, 42 and 60 are necessary by that argument. Suppose the residues at 30 and 42 agree modulo 6.

* The class at 22 must occur with an odd residue and a private point.
* If 60 also agrees with 30 modulo 6, 66 must occur at 3 or 5 modulo 6 with a private point. If all four residues at 30, 42, 60 and 66 agree modulo 6, 88 must occur with an odd residue and a private point.
* If 66 is absent, has an even residue or has residue 1 modulo 6, 60 must disagree with 30 modulo 6 and 88 must occur with an odd residue and a private point.
* If 88 is absent or even, 66 must have residue 3 or 5 modulo 6 and a private point. In this case, agreement of 60 with 30 implies disagreement of 66 with 30 modulo 6.

A private point of a class is an integer it alone covers. No further restrictions on directions are used. These conclusions concern only the specified branch of the reduction for Erdős problem 273.

## Proof

Use [the transformed regions and placement alphabet](../routes389/README.md#proof) in modulus order 30, 42, 22, 60, 66, 70, 88. In particular 30 has code 0, and a class at 22 or 88 placed in the original odd parity has code 0, allowing both full regions. For an absent class or a class serving no free point use the nominal code 3. The [quarter proof at 70](../quarter70/README.md) removes one word from the 63 of the preceding reduction. This leaves 62 words. Exactly 30 of them begin with `00`, the case of agreement in the theorem.

Apply [the whole-region inequality](../wide389/README.md#whole-region-comparisons) to each of the 21 additional words in [the source map](sources.txt). The weights and orders are in [whole.gz](whole.gz). The [first computation](replay.txt) sums 1,225 regional tests and 3,409 shape terms. Its smallest margin, rounded down at scale $10^{15}$, is 1,975,371,334. The [second calculation](confirm.txt) uses the original grid and computes the charges independently. Its minimum is also 1,975,371,334. The [word audit](audit.txt) tests membership against the earlier exclusions, including the two words eliminated by the half comparisons.

Of the 62 words, 41 now remain. All 16 earlier words beginning with `003` are excluded. The nine remaining words beginning with `00` are

~~~text
0000000  0000100  0000103
0001000  0001003  0001100  0001103
0001300  0001500
~~~

Thus an even or missing 22 is impossible. The first three words are exactly those with agreement at 60. All three require an odd 66, and the first word also requires an odd 88. The last two words are exactly those permitting an even or absent 66, and both require 60 in region 1 and 88 odd. A residue 1 modulo 6 at 66 is already covered by 6 and may be deleted. In all three words ending in 3, the code of 66 is 0 or 1. It is 1 if 60 is in region 0. In each assertion, if the specified necessary class had no private point, delete that class alone. The assumptions in the corresponding assertion are preserved, and nominal placement on the original even parity now gives a forbidden word.

The result also gives a restriction on simultaneous redundancy. Suppose 66 and 88 are each removable on their own. Remove 66 first. The conclusion for an absent 66 forces 60 to disagree with 30 and 88 to have an odd private point in the reduced cover. That point must originally have belonged to 66 as well, since 88 was removable. No other class covers it. In particular $a_{66}\equiv a_{88}\not\equiv a_{22}\pmod{22}$. This argument does not give a private point of either class in the original cover.

## Reproduction

Run from this directory using the [same input tables and setup](../routes389/README.md#replay). The first check accepts `--fast` after the two directory arguments when the compiled helper is available. The final argument to the independent check is the number of workers.

~~~sh
python3 -B check.py "$NOTE25" "$UPDATE"
python3 -B confirm.py "$NOTE25" "$UPDATE" 3
python3 -B audit.py
~~~

The optional proposal search uses NumPy and HiGHS. Each run starts with the existing orders from [extra.gz](../routes389/extra.gz) and [paths.gz](../routes389/paths.gz) whose prefixes start with `00`. Each batch preserves earlier cuts when moving to another word. The first two searches of `0030100` and `0031100` ended with negative objectives after twelve solves in batches B and C. Batch D starts with those two words. A negative objective is inconclusive.

~~~sh
out=$(mktemp -d)
for batch in W B C D
do
  python3 -Bu search.py "$NOTE25" "$UPDATE" "$out" "$batch"
done
python3 -B assemble.py "$out"
python3 -B - "$out/whole.gz" <<'PYTHON'
import gzip, json, sys
assert json.load(gzip.open("whole.gz")) == json.load(gzip.open(sys.argv[1]))
PYTHON
~~~

Different solver versions may select different bases. Only the exact checks are needed for the proof.

## Adaptive choice of caps

There is a stronger conclusion for the same twelve pairs under the same hypothesis $a_{30}\equiv a_{42}\pmod6$. **Both 22 and 66 must have odd residues and private points.** In fact 66 must lie at 3 or 5 modulo 6, and the two classes are disjoint since 22 divides 66.

Apply the same whole-region comparison to each of four more words in [extra.gz](extra.gz). Keep the original moduli, combined high estimates and full domain. There is no assumption about a second private point of 70. The only change is how the numerical search selects orders and triples of caps in thousandths. Each triple is priced independently of the search. Here are the lower bounds from [the first calculation](extra.txt) at scale $10^{15}$. Compare [the independent computation](extra-confirm.txt).

| Word | Tests | Shape records | First floor |
|---|---:|---:|---:|
| `0000000` | 173 | 151 | 55222650 |
| `0001003` | 156 | 152 | 773158260 |
| `0001300` | 119 | 161 | 850004302 |
| `0001500` | 107 | 162 | 376957054 |

Both calculations give a minimum of 55,222,650. The first is one unit more conservative for two words. Each positive margin contradicts coverage. The [updated enumeration](audit.txt) leaves 37 normalized words. Of these 32 have different regions for 30 and 42. The five with agreement are

~~~text
0000100  0000103  0001000  0001100  0001103
~~~

In each of the five, 66 has code 0 or 1. Removing a redundant 66 gives a cover where 66 can be assigned nominally to region 3. This contradicts the list and proves the private point assertion. The only word with 66 in the region of 30 is `0001000`. Thus agreement of 30, 42 and 66 forces 60 into the opposite region and forces an odd 88 with a private point. The private point follows by deleting 88 alone if redundant. If in addition 88 agrees with 66 modulo 22, its private points must lie in the region of 60. Its part in the region of 30 is covered by 66, and 6 covers the other odd progression. In particular **30, 42, 60 and 66 cannot all agree modulo 6**.

The [tests of the second region](../point1/README.md) are separate. They use the extra hypothesis that 70 has no private point in that region and cover two of the four words excluded here. Their count must not be subtracted again.

### Replaying the four comparisons

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" --fast --extra
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 4 --extra
~~~

For the exploratory search use [the local separation routine](../trim162/adaptive.py). It first ranks triples by the current fractional placement, then varies one cap at a time with successively smaller steps. This only proposes inequalities. It need not find the best caps. Start afresh on each word with the orders of the old comparisons beginning with `00` and the 21 new ones above. Search for up to 90 solves, stopping at a proposal above the search threshold. For the first two words the objective was still negative after 90 solves. Retain the orders and caps from their final trials, add these to the same initial pool and restart with a fresh basis for up to 80 solves. The two positive proposals occurred at solves 37 and 7 of the second stage.

~~~sh
out=$(mktemp -d)
for w in 0000000 0001003 0001300 0001500
do
  python3 -Bu adaptive.py "$NOTE25" "$UPDATE" "$out" "$w" 1
done
for w in 0000000 0001003
do
  python3 -Bu adaptive.py "$NOTE25" "$UPDATE" "$out" "$w" 2
done
python3 -B - "$out" <<'PYTHON'
import gzip, json, sys
from pathlib import Path
out = Path(sys.argv[1])
for w,cert in json.load(gzip.open("extra.gz")).items():
    assert json.load(gzip.open(out / (w + ".gz"))) == cert
PYTHON
~~~

### Unsuccessful probes

The [diagnostic table](probes.csv) shows floating-point objectives in thousandths for the 32 words starting with `01` after thirteen solves each and for all five words starting with `00` after ninety solves with adaptive caps. The former use the standard menu with earlier orders from `01` and reuse cuts within each batch. These negative results prove nothing about the feasibility of a covering. To repeat the probes run

~~~sh
out=$(mktemp -d)
for batch in 010 013
do
  python3 -Bu search.py "$NOTE25" "$UPDATE" "$out" "$batch"
done
for w in 0000100 0000103 0001000 0001100 0001103
do
  python3 -Bu adaptive.py "$NOTE25" "$UPDATE" "$out" "$w" 1
done
~~~

A separate [exact reuse calculation](reuse.csv) keeps each of the 72 whole-region weight systems fixed in turn (47 from the earlier reduction and 25 here). It recalculates the total prices of the seven prescribed labels for each remaining word by the [same rule as before](../routes389/README.md#scope-of-the-reduction). The largest of the 72 margins is negative in every row. The closest is `0001000`, using the weights from `0000000`, with floor $-516633044952$ at scale $10^{15}$. This only tests individual weight systems. New weights or a joint repricing of tests could still work.

~~~sh
INCLUDE_WHOLE=1 python3 -Bu ../routes389/reuse.py "$NOTE25" "$UPDATE" --fast
~~~
