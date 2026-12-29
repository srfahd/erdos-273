"""Check both positions of 210 against a separate or nested 420."""
from collections import Counter

if not __debug__:
    raise RuntimeError("Enable assertions")


def run():
    full=set(range(420))
    counts=Counter()
    for d in range(1,210,2):
        D={d,d+210}
        for e in D:
            E={e}
            # Assume all private points of D lie in E, with no 420.
            assert (full-D)|(D-E)|E==full
            counts["absent"]+=1
            for f in range(420):
                F={f}
                if F<=D:
                    if E==F:
                        assert not E-F
                        counts["same lift"]+=1
                    else:
                        assert F==D-E
                        counts["other lift"]+=1
                    continue
                B={f%210,f%210+210}
                assert B.isdisjoint(D)
                # With no extra coverage, the unchanged classes must
                # cover every point except the old F and the retained E.
                fixed=full-(E|F)
                assert fixed|B|E==full
                assert B-(fixed|E)==F-(fixed|D)
                counts["exchange"]+=1
    print(sorted(counts.items()))
    print("PASS")


if __name__=="__main__":
    run()
