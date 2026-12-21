#include <algorithm>
#include <cstdio>
#include <vector>
using namespace std;
using Wide = __int128;
#include "state.h"
constexpr int M = 31 * 32;
constexpr int J = 500000;
constexpr Wide W = Wide(1) << 72, P = Wide(1) << 50, V = Wide(1) << 20,
               L = Wide(1) << 38;
Wide up(Wide a, Wide b) { return (a + b - 1) / b; }
double val(Wide x, Wide base) { return (double)x / (double)base; }
int main() {
  vector<bool> prime(8000001, true);
  for (int i = 2; i * i < 8000001; i++)
    if (prime[i])
      for (int j = i * i; j <= 8000000; j += i)
        prime[j] = false;
  vector<Wide> d(start, start + M + 1), n(M + 1), upper(M + 1);
  for (int i = 0; i <= M; i++)
    upper[i] = roots[i % 32] << (i / 32);
  Wide sum = 0, E1 = 3 * L, E3 = 975 * L;
  int k = 4;
  for (int p = 11; k < J && p <= 8000000; p++)
    if (prime[p]) {
      if (p > 4300) {
        Wide add = 0;
        for (int i = M; i >= 0; i--) {
          Wide f = 20 * upper[i] - 7 * V * (p - 1);
          if (f <= 0)
            break;
          add += (d[i] * f);
        }
        sum += up(add, 13 * V * (p - 1));
      }
      if (k % 100000 == 0 || k == 1000)
        printf("k %d p %d cost %.10f E1 %.4f E3 %.2f\n", k, p, val(sum, W),
               val(E1, L), val(E3, L));
      E1 += up(E1 * 20, 13 * (p - 1));
      Wide r = p;
      if (p < 1000)
        E3 += up(E3 * 20 * (7 * r * r - 2 * r + 1),
                 13 * (r - 1) * (r - 1) * (r - 1));
      else
        E3 += up(E3 * 11, r);
      Wide mass = up(P * (13 * r - 20), 13 * r);
      for (int i = 0; i <= M; i++)
        n[i] = mass * d[i];
      Wide base = 13 * r;
      for (int t = 1; t <= 20; t++) {
        base *= r;
        Wide a = up(P * 20 * (r - 1), base);
        int j = shifted[t + 1];
        if (a <= 1) {
          a = 2;
          j = shifted[21];
        }
        for (int i = 0; i < M - j; i++)
          n[i + j] += d[i] * a;
        Wide last = 0;
        for (int i = M - j; i <= M; i++)
          last += d[i];
        n[M] += last * a;
        if (a == 2 && j == shifted[21])
          break;
      }
      for (int i = 0; i <= M; i++)
        d[i] = (n[i] + P - 1) >> 50;
      k++;
    }
  if (k != J)
    return 1;
  // E[D^3]/2^62 + E[D] x 10^-11 for omitted states.
  Wide finite =
      20 * (up(E3 * (W / L), Wide(1) << 62) + up(E1 * (W / L), 100000000000LL));
  Wide tail = up(2 * E3 * (W / L), Wide(J - 1) * (J - 1) * 13 * 13 * 18);
  printf("cost %.12f finite %.10f tail %.10f TOTAL %.10f\n", val(sum, W),
         val(finite, W), val(tail, W), val(sum + finite + tail, W));
  return (sum + finite + tail) * 1000 >= 34 * W;
}
