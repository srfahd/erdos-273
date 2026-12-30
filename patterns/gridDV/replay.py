"""Use the existing fixed-price replay on the addresses repaired here."""
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from batch420DV import replayVectors as previous

if __name__=="__main__":
    previous.where=here
    previous.run()
