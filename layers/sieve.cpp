#include <cassert>
#include <cstdint>
#include <cstdio>
#include <vector>
using namespace std;
int cap(int p, int d) {
  switch (p) {
  case 11:
    return d == 1 ? 157 : 158;
  case 13:
    return d == 1 ? 162 : 164;
  case 17:
    return d == 1 ? 170 : 157;
  case 19:
    return d == 1 ? 174 : 152;
  case 23:
    return d == 1 ? 191 : 166;
  case 29:
    return 193;
  case 31:
    return 194;
  case 37:
  case 41:
    return 212;
  case 43:
  case 47:
  case 53:
    return 240;
  case 59:
  case 61:
  case 67:
  case 71:
    return 255;
  default:
    return p <= 101 ? 275 : 285;
  }
}
int main() {
  const int N = 50000000;
  vector<uint16_t> spf(N + 1);
  vector<bool> prime(N + 1, true);
  for (int p = 2; p * p <= 2 * N + 1; p++)
    if (!spf[p]) {
      if (p != 2)
        for (int j = (p * p - 1) / 2; j <= N; j += p)
          prime[j] = false;
      for (int j = p * p; j <= N; j += p)
        if (!spf[j])
          spf[j] = p;
    }
  int count = 0;
  for (int k = 20000001; k <= N; k++)
    if (prime[k]) {
      int rem = k, largest = 0;
      long long y = 1, d = 1;
      while (rem > 1) {
        int p = spf[rem] ? spf[rem] : rem;
        int a = 0;
        while (rem % p == 0) {
          ++a;
          rem /= p;
          if (p > 7 && (a == 1 || (p < 31 && a == 2))) {
            y *= cap(p, a);
            d *= 100;
          }
        }
        largest = p;
      }
      count++;
      if (100000000 * (__int128)y > 65 * (__int128)d * (2 * k))
        printf("%d %lld %lld %d\n", 2 * k, y, d, largest);
    }
  fprintf(stderr, "primes=%d\n", count);
}
