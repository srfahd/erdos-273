"""Reproduce the two region placements, the half test and two failed transfers."""
from pathlib import Path
import subprocess
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
from position180V import replay

if __name__=="__main__":
    replay.groups={"late240V":8,"force336V":8,"high336V":2,"half240V":68}
    replay.extra={"force336V":["direct"],"half240V":["reviewHalf240"]}
    replay.main()
    if "--full" in sys.argv and "--only" not in sys.argv:
        start=sys.argv.index("--full")+1
        inputs=[Path(p).resolve(strict=True) for p in sys.argv[start:start+2]]
        here=root/"half240V"
        out=subprocess.check_output([sys.executable,"-B","reviewFour.py",*inputs,"--signed"],cwd=here)
        assert out==(here/"reviewFour.txt").read_bytes()
        print("MATCH half240V/reviewFour.txt")
        for mode in ("fast","signed"):
            print("MATCH",replay.compare("limit336V",mode,inputs))
        print("PASS 17 transcripts including two diagnostic runs")
