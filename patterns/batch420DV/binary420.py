"""Nonnegative remaining gains permit these two-coordinate restrictions."""
import json
from pathlib import Path
import sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
axis='quarter280-eighth336/420/462'


def verify(data):
    tags={q+p+'S'+i for q in '03' for p in 'BCDF' for i in ('02' if q=='0' else '0')}
    assert set(data)==tags
    def bound(tag,source,values):
        row,=[r for r in data[tag] if r['source']==source]
        gains=row['gain']
        assert all(min(col.values())>=0 for col in gains.values())
        entries=[v for key,v in gains[axis].items()
                 if all(int(key.split('/')[index])==values[n]
                        for index,n in ((1,420),(2,462)) if n in values)]
        assert len(entries)==54//(3**sum(n in values for n in (420,462)))
        margin=row['base']+min(entries)+sum(gains[str(n)][str(r)] for n,r in values.items()
                                             if n not in (420,462))
        assert margin>0
        return margin
    print('case source forbidden pair minimum')
    print('all q 420:4,462:5',min(bound(t,'q',{420:4,462:5}) for t in tags))
    for tag,source,pair in (
        ('0FS0','q',{420:10,630:0}),
        ('0FS2','placements',{240:10,448:0}),
        ('3DS0','q',{396:5,630:0}),
        ('3DS0','q',{396:11,630:0}),
        ('3FS0','p',{240:10,420:4}),
        ('3FS0','p',{240:22,420:4})):
        print(tag,source,','.join(f'{m}:{v}' for m,v in pair.items()),bound(tag,source,pair))
    print('PASS')
if __name__=='__main__':
    path=Path(sys.argv[1]) if len(sys.argv)>1 else here/'cuts.json'
    verify(json.loads(path.read_text()))
