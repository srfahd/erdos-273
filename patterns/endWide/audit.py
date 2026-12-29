"""Recheck the exhaustive positions, regional diagrams and coefficient tables."""

import check
from end333T.audit import verify

if not __debug__:
    raise RuntimeError("Enable assertions")

if __name__=="__main__":
    for cut in check.cuts:
        verify(cut,check.tags,check.here)
    print("PASS")
