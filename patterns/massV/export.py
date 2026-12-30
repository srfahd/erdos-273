"""Export one binary axis per label of the seventeen-modulus set."""
import gzip
import json
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
S=(112,180,280,336,400,420,630,700,1008,1050,1200,1800,2520,2800,4200,6300,12600)


def main(dest):
    with gzip.open(here/"signed.gz","rt") as f:
        labels=list(map(int,next(f).split()[4:]))
        result={}
        for line in f:
            cut,tag,n,b,*p=line.split()
            gain=dict(zip(labels,map(int,p),strict=True))
            values={str(m):{"present":0,"absent":gain[m]} for m in S}
            result[cut+"-"+tag]=[dict(base=int(b),gain=values)]
    assert len(result)==280 and len(labels)==506
    dest.write_text(json.dumps(result))


if __name__=="__main__":
    main(Path(sys.argv[1]))
