"""Transport the third of 180 and the sixteenth of 352 before fixing 240."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check

# On the large parity, write x = 2t (mod 32), x = z+3j (mod 27).
CRT = {(x%32,x%27):x for x in range(864)}
assert len(CRT)==864


@cache
def transport(mask,rotation):
    # XOR only in quarter 3. Rotate the nine positions of R0 cyclically.
    # This sends the specified third to 0 and preserves all descendants.
    def move(x):
        b = x%32
        if b%8==6:
            b ^= 2*mask
        c = x-3*rotation if x%6==0 else x
        return CRT[b,c%27]
    image = tuple(map(move,range(864)))
    assert len(set(image))==864
    for a,b in product(range(1,6),range(4)):
        modulus = 2**a * 3**b
        assert all(image[x]%modulus==image[x%modulus]%modulus for x in range(864))
    # The finer directions of 240 and 576 are already normalized at 112.
    # Check every subsequent move against all fourteen support restrictions.
    rows = (check.source.here/"signed.txt").read_text().splitlines()[10:-1]
    assert len(rows)==14
    for row in rows:
        n,d,*residues = map(int,row.split())
        assert n%d==0 and 864%d==0
        allowed = set(residues)
        assert all((x%d in allowed)==(y%d in allowed) for x,y in enumerate(image))
    return image


def profiles():
    seen = Counter()
    cells = {}
    count = 0
    # In A the third of 180 is not marked. In D start from all three.
    for qi,h,s,r,d in product(("00","02","30"),(0,1),range(4),range(4,48,6),(-1,0,1,2)):
        q,i = map(int,qi)
        marked = q==3 and h==1
        mask = 4*s if marked else 0
        image = transport(mask,max(0,d))
        assert image[2*i]%16==2*i
        assert image[2*q]%8==2*q
        if marked:
            assert image[2*(q+4*s)]%32==6
        e = image[r]%16//2
        tag = f"{q}XL{i}{h}{'D' if d>=0 else 'A'}{e}"
        code = check.code_for(tag)
        seen[tag] += 1
        assert check.allowed(240,image[r]%48,code,None,check.cut)
        for z,t,j in product((0,1),range(16),range(9)):
            x = CRT[2*t,z+3*j]
            y = image[x]
            u,v = y%32//2,y%27//3
            assert y%6==x%6
            assert ((x-r)%48==0)==(z==1 and u%8==e)
            if marked:
                assert ((x-2*(q+4*s))%32==0)==(y%32==6)
            a = 200+240*(x%6==0)+40*(x%4==2)+200*(x%8==2)+200*(x%12==6)
            a += 200*((x-r)%48==0)
            if d>=0:
                assert (x%12==0 and x%9==3*d)==(y%36==0)
                a += 200*(x%12==0 and x%9==3*d)
            b = (x%4==0)+(x%6==4)+(x%16==2*i)+(x%18==10)+(x%54==28)
            c = 1+(x%6==4)+(x%8==2*q)+(x%18==4)+(x%9==4 and x%4==2*h)
            if marked:
                c += (x%32==2*(q+4*s))
            assert check.position(z,u,v,0,code[14:])==(a,b,c,x%12==6)
            assert not z or a+8<=648
            assert x%8!=2 or z or a+8==888
            assert cells.setdefault((tag,z,u,v),(a,b,c))==(a,b,c)
            count += 1
    assert len(seen)==96
    assert set(seen)=={k for k,_ in check.weights()}
    assert len(cells)==96*2*16*9
    print("raw profiles",sum(seen.values()),"tags",len(seen),"cells",count)
    print("profile multiplicities",sorted(Counter(seen.values()).items()))
    return cells


@cache
def correction(a,b,c,d,e,f):
    # Integrate the two nested events of sizes w and v in R1.
    v = Q(200,1000-d)
    U = min(Q(1),Q(992-a,1000-d))
    w = min(v,max(v/5,Q(a+208-d,1000-d)))
    assert 0<=w<=v<=U
    def loss(p,k,cap):
        return 1-min(Q(1),Q(1000*(p-k),p*(1000-cap)))
    B,C = loss(7,b,e),loss(11,c,f)
    return U*B*C+w*C*(loss(7,b+2,e)-B)+v*B*(loss(11,c+1,f)-C)


def run():
    check.install()
    cells = profiles()
    tests = 0
    credits = {}
    for tag,cert in check.weights():
        code = check.code_for(tag)
        weight = 0
        saving = Q()
        for key,w in cert:
            if key[0]!='p':
                continue
            _,z,l,u,d,e,f,order = key
            weight += w
            if z!=1:
                assert not check.t.envelope(z,l,u,(d,e,f),code)[3]
                continue
            val = sum(correction(*cells[tag,z,t,j],d,e,f)
                      for t,j in product(range(u,16,2**(l-1)),range(9)))/864
            assert val==check.t.envelope(z,l,u,(d,e,f),code)[3]
            saving += w*val
            tests += 1
        credits[tag] = saving*10**15//weight
    print("R1 tests",tests)
    for mode in ("fast","signed"):
        rows = (check.here/(mode+".txt")).read_text().splitlines()[1:]
        checked = {}
        for line in rows:
            tag,n,b,credit,v = line.split()
            assert credits[tag]==int(credit) and int(v)==int(credit)+int(b)
            assert tag not in checked and int(v)>0
            checked[tag] = int(v)
        assert checked.keys()==credits.keys()
        print(mode,len(checked),min(checked.values()))
    print("PASS")


if __name__=="__main__":
    run()
