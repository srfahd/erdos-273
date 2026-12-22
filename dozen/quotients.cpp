#include <algorithm>
#include <cassert>
#include <cstdio>
#include <vector>
using namespace std;
using i64 = long long;

// Simultaneous values of pi(floor(B^2 / i)), 1 <= i <= B.
// lo[x] tracks [2,x], hi[i] tracks [2,floor(B^2/i)].
// Keep each prime itself when removing its composites.
constexpr i64 B = 1000000, N = B * B;

int main() {
  vector<int> lo(B + 1);
  vector<i64> hi(B + 1);
  for (i64 i = 1; i <= B; i++) {
    lo[i] = i - 1;
    hi[i] = N / i - 1;
  }
  for (i64 p = 2; p <= B; p++) {
    if (lo[p] == lo[p - 1])
      continue;
    i64 k = lo[p - 1], square = p * p;
    i64 last = min(B, N / square), split = min(B / p, last);
    for (i64 i = 1; i <= split; i++)
      hi[i] -= hi[i * p] - k;
    for (i64 i = split + 1; i <= last; i++)
      hi[i] -= lo[N / (i * p)] - k;
    for (i64 j = B; j >= square; j--)
      lo[j] -= lo[j / p] - k;
  }
  assert(lo[B] == hi[B]);
  for (i64 i = B; i >= 1; i--)
    printf("%lld %lld\n", N / i, hi[i]);
}
