from joint import data, update, cost, inflate, ceil, S, N, K


def direct(cut, a, b):
    table, E, B, cuts = data()
    mom = [S] + [0] * K
    finite = 0
    for n, t in B:
        c, d = (a, b) if cut < n <= 1000000 else (20, 13)
        mom = update(mom, n, t, c, d)
        E = inflate(E, n, t, c, d)
        if n > cut:
            finite += t * cost(n, mom, table, c, d)
    return finite + ceil(E, N * N)


if __name__ == "__main__":
    for threshold in (4300, 200000):
        z = direct(threshold, 17, 10)
        v = int(
            next(
                line.split()[-1]
                for line in open("joint.txt")
                if line.startswith(f"change {threshold} ")
            )
        )
        print(threshold, z, v, z - v, flush=True)
        assert abs(z - v) < 10**12
