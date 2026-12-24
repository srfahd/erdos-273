# Fixed placement experiment at 127

**Update, 24 December 2026.** The [projected survivor proof](projected.md) now covers all placements through 127. The following diagnostic records the earlier failure without this correction.

This [experiment](probe.py) is separate from the [theorem through 113](../README.md). Extend the stage and crossing data by one prime with the same marginal multipliers. Set the target to 0.185200. The resulting nominal escape is about 0.00001955652557 **if** every placement can meet this target.

An exploratory prefix run had 8,147 roots. Retrying whole roots, first with the main table and then with the fitted table and conditional test, left 21. For each of these roots take the first pair of phases at 180 and 210 that failed in the second pass. These are the last two columns of the [21 inputs](phases.txt). The other columns are in the usual 16-modulus order.

The diagnostic rechecks these 18-tuples separately using **both** tables and the conditional test. A root with two different failing pairs in the two passes need not fail on this particular pair in both. The [run](../../checks/cut127.txt) leaves 11 of the 21 inputs unresolved by either table.

A zero denotes success, including success via conditional search. A positive entry is the best forest deficit tested in units of $1/(100H)$, with $H=16003008000000000$. It is neither the deficit after any partial conditional search nor a lower bound on what other tests can achieve. For instance, rows 6 and 21 give 1879299010294784 units with the better table. This is no evidence for existence of a cover.

From the repository root run

    python3 -B -m cut.next.probe --rebuild

The flag checks the new stage, payment replay and crossing only. The inputs through 113 are checked separately by the main verifier.
