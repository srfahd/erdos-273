"""Cross-check the thirteen comparison tables under local omission of 70."""
from collections import Counter
from itertools import product
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")
root = Path(__file__).resolve().parent.parent
cuts = ("555T","553T")
fixed = dict(other0100="555T",other553T="553T",demand270="555T",demand553="553T",
             close270="555T",close553="553T",residual270="555T",residual553="553T",
             finish101="555T",finish553="553T")
dirs = (*fixed,"prefix270","side101","right101")


def table(mode):
    rows = {}
    for folder in dirs:
        text=(root/folder/(mode+".txt")).read_text().splitlines()
        header=([] if folder in fixed else ["geometry"])+["case","tests"]
        if not folder.startswith("other"):
            header.append("grouped")
        if folder.startswith(("finish","prefix","residual")):
            header.extend(("base","credit"))
        header.append("margin")
        assert text[0].split()==header
        for line in text[1:]:
            assert len(header)==len(line.split())
            record=dict(zip(header,line.split()))
            cut=record["geometry"] if "geometry" in record else fixed[folder]
            key=cut,folder,record["case"]
            tests,margin=int(record["tests"]),int(record["margin"])
            grouped=int(record.get("grouped",0))
            assert cut in cuts and key not in rows and tests>=grouped>=0 and tests and margin>0
            if "credit" in record:
                assert margin==int(record["base"])+int(record["credit"])
            rows[key]=(tests,grouped,margin)
    return rows


def split(s,x,y,t):
    # x is the transformed residue of 112 modulo 16. y is the quarter of 88.
    # A small 112 needs no normalization. If the quarter of 112 is
    # in the half of 40, it is fixed. Otherwise the two are interchangeable.
    if x%2:
        return "S",None
    e=x//2
    if not s and e%4==2:
        return "Q"+str(1 if y%2 else y),None
    if e%2==s:
        return "H"+str(e%4),None
    if not s:
        return "H1",None
    # Here s=1 and e is even. Simultaneously send e to zero on the
    # even half. Only quarter 3 of 88 needs the adjusted address of 352.
    q=y if y%2 else y^(e%4)
    if t%2:
        return "Q"+str(q),"s"
    u=t//2
    if u%2==0:
        u^=e
    return "Q"+str(q),str(u%4 if u%4 else u%8)


def end(i,b,c):
    # Membership of 330, third of 198, half and third of 396.
    if not i:return "X"
    if b<0:return "Y"
    if not b:return "G"
    if c<0:return "Z"
    h,f=divmod(c,3)
    if b==2:
        f=(-f)%3
    return str(h)+str(f)


def select(cut,bits,where,small,suffix,u,agree,leaf):
    # Return all table names that could apply. A row is eligible only if
    # published for this geometry. Test generic as well as refined cases.
    if not agree or where=="outside":
        files=("other0100","other553T") if not agree else ("demand270","demand553")
        special="C" if small else ("R" if where=="R" else "X")
        return [(cut,f,special if bits=="111" else bits) for f in files]
    if bits=="111":
        if small:
            return [(cut,"prefix270","C-"+where)]
        return [(cut,f,where+suffix) for f in ("close270","close553")]
    if bits!="101":
        labels=[where]+([suffix] if where=="R" else [])
        return [(cut,f,bits+"-"+s) for f in ("prefix270","residual270","residual553")
                for s in labels]
    if where!="R":
        return [(cut,"side101",where+suffix)]
    parity=suffix+("C" if small else "A")
    options=[(cut,"right101",s) for s in (suffix,parity)]
    if parity=="Q3A":
        options.append((cut,"right101",parity+u))
        if u=="3":
            options.extend((cut,f,leaf) for f in ("finish101","finish553"))
    return options


def run():
    fast,signed=table("fast"),table("signed")
    assert fast.keys()==signed.keys() and len(fast)==244
    assert all(fast[k][:2]==signed[k][:2] for k in fast)
    leaves=Counter(end(*q) for q in product(range(2),range(-1,3),range(-1,6)))
    assert sum(leaves.values())==56
    # After fixing 126, either 270 is outside or it has one of nine
    # positions in either large region. The outside case includes absence.
    zones=Counter(["outside"]+["R"]*9+["L"+str(int(j%3!=0)) for j in range(9)])
    seen=Counter()
    for cut in cuts:
        for n in range(8):
            bits=format(n,"03b")
            choices=Counter(split(n//4,x,y,t) for x,y,t in
                            product(range(16),range(4),range(32)))
            for (s,u),where,r,g,k in product(choices,zones,range(2),range(2),leaves):
                options=select(cut,bits,where,r,s,u,g,k)
                found=[key for key in options if key in fast]
                assert len(found)==1, (cut,bits,where,r,s,u,g,k,found)
                seen[found[0]]+=choices[s,u]*zones[where]*leaves[k]
        total=sum(v for (c,f,t),v in seen.items() if c==cut)
        assert total==8*19*2*2*16*4*32*56
        print(cut,"nominal choices",total)
    assert seen.keys()==fast.keys()
    for label,cut in (("555T","555T"),("553T","553T"),("both",None)):
        keys=[k for k in fast if not cut or k[0]==cut]
        print(label,"comparisons",len(keys),"tests",sum(fast[k][0] for k in keys),
              "grouped",sum(fast[k][1] for k in keys))
        for mode,data in (("fast",fast),("signed",signed)):
            print(mode,"minimum",*min((data[k][2],*k) for k in keys))
    print("PASS")


if __name__=="__main__":
    run()
