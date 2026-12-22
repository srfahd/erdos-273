// All 7-smooth admissible moduli above 10000 were charged at full
// density. For finitely many of them subtract the guaranteed loss
// for the actual weight, separately for each projected modulus.
I mass[Q + 1] = {};
void extras(I n, int k) {
  static const int primes[] = {2, 3, 5, 7};
  if (k == 4) {
    if (n <= 10000)
      return;
    for (I i = 3; i * i <= n + 1; i += 2)
      if ((n + 1) % i == 0)
        return;
    mass[gcd(n, I(Q))] += H / n;
    return;
  }
  for (; n <= 10000000; n *= primes[k])
    extras(n, k + 1);
}
I outside() {
  I save = 0;
  for (int i = 0; i < D0; i++) {
    int d = order[i];
    if (mass[d]) {
      int peak = *max_element(counts[i], counts[i] + d);
      assert(0 <= peak && d * peak <= 100 * Q);
      save += I(__int128(mass[d]) * (100 * Q - d * peak) / Q);
    }
  }
  return save;
}
