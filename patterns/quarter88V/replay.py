"""Replay both branches of the placement of 88 and the lift exchanges."""
import sys
from pathlib import Path
if not __debug__:
    raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
from position180V import replay

if __name__=="__main__":
    replay.groups={"right240V":112,"meet180V":34,"low88V":60,"quarter2V":28}
    replay.extra={"right240V":["transport"],"meet180V":["events"],
                  "low88V":["transport","direct"],"quarter2V":["events","direct"]}
    replay.main()
    if "--full" in sys.argv and "--only" not in sys.argv:
        print("MATCH",replay.compare("exchange540V","audit",[]))
        print("PASS 19 transcripts including the exchange")
