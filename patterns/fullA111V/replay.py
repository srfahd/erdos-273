"""Verify the comparison counts and optionally reproduce all ten transcripts."""
from pathlib import Path
import subprocess
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
from position180V import replay

if __name__=="__main__":
    replay.groups={"close270V":6,"leftJointV":168}
    replay.extra={"leftJointV":["direct","reviewLeftAssumptions"]}
    replay.main()
    if "--only" not in sys.argv:
        for folder,name in (("fullA111V","product"),("close270V","reviewCloseRanks")):
            directory=root/folder
            args=[]
            if name=="reviewCloseRanks":
                if "--full" not in sys.argv:continue
                start=sys.argv.index("--full")+1
                args=[Path(s).resolve(strict=True) for s in sys.argv[start:start+2]]+["--signed"]
            actual=subprocess.check_output([sys.executable,"-B",name+".py",*args],cwd=directory)
            assert actual==(directory/(name+".txt")).read_bytes()
            print(f"MATCH {folder}/{name}.txt")
        if "--full" in sys.argv:print("PASS 10 transcripts")
