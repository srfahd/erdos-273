// Specialized to p=5, q=7, r=11, target=0 and the pair (70,210). Build with
// clang++ -O3 -ftrapv -std=c++17 -shared -fPIC grouped.cpp -o grouped.so
#include <algorithm>
#include <cstdint>
#include <cstring>
using std::max;
using std::min;
using I = int64_t;
using Wide = __int128;
constexpr int count = 517, N = 25;
struct Grid {
  I value[N];
  I add(const Grid &other) {
    I best = 0;
    for (int t = 0; t < N; ++t) {
      value[t] += other.value[t];
      best = max(best, value[t]);
    }
    return best;
  }
  I shifted(const Grid &delta, I n) const {
    I best = 0;
    for (int t = 0; t < N; ++t)
      best = max(best, value[t] + n * delta.value[t]);
    return best;
  }
};

extern "C" int price(int d5, int d7, int d11, const int *labels, int rows,
                     const I *events, I *output) {
  static_assert(sizeof(Wide) == 16);
  Wide totals[count] = {};
  constexpr I F = 78125, G = 117649, H = 161051;
  const I L = F * (1000 - d5), V = G * (1000 - d7), W = H * (1000 - d11);
  I u[9] = {L}, v[7] = {V}, w[6] = {W};
  for (int k = 1, power = 5; k <= 7; ++k, power *= 5)
    u[k] = F * 1000 / power;
  for (int k = 1, power = 7; k <= 6; ++k, power *= 7)
    v[k] = G * 1000 / power;
  for (int k = 1, power = 11; k <= 5; ++k, power *= 11)
    w[k] = H * 1000 / power;
  const I unit = u[1] - u[2];
  // The affine objective on (s,t) is x*t + y*s + N(s,t).
  // For all labels together abs(value) <= (2 + 517/7)*G*H*10^6 < 2^61.
  Grid origin, jump[7][6];
  int h = 0;
  for (I s : {I(0), v[3], v[2], v[1], V})
    for (I t : {I(0), w[3], w[2], w[1], W}) {
      origin.value[h] = -G * d7 * t - H * d11 * s;
      for (int i = 0; i <= 6; ++i)
        for (int j = 0; j <= 5; ++j)
          jump[i][j].value[h] =
              i && j ? min(s, v[i]) * min(t, w[j]) : (i ? v[i] * t : w[j] * s);
      ++h;
    }
  for (int e = 0; e < rows; ++e, events += 4) {
    Grid grid[8];
    for (auto &g : grid)
      g = origin;
    I balance = -d5 * F, n = 0, last0 = 0;
    Wide last[8] = {};
    for (int m = 0; m < count; ++m) {
      auto r = labels + 5 * m;
      if (m < 2) {
        if (r[0] > events[0] || r[1] > events[1] || r[2] != 1 ||
            r[3] != 1 || r[4] != 0)
          return 1;
        if (m == 1) continue;
      }
      if (r[0] > events[0] || r[1] > events[1])
        continue;
      const int k = r[2], i = r[3], j = r[4];
      Wide gain = 0, strip = 0;
      const bool pure = (!i && !j);
      if (pure) {
        I old = balance;
        balance += u[k];
        gain = Wide(max<I>(balance, 0) - max<I>(old, 0)) * V * W;
      }
      for (int a = pure ? 1 : k; a < (pure ? 2 : 8); ++a) {
        I best = 0;
        if (a == 1 && k == 1 && i == 1 && j == 0)
          n += (m > 0);
        else if (m == 0) {
          grid[a].add(jump[i][j]);
          best = grid[a].add(jump[i][j]);
        }
        else if (!pure)
          best = grid[a].add(jump[i][j]);
        if (a == 0) {
          // With only labels coprime to five every rank coincides with rank
          // zero.
          strip = Wide(best - last0) * L;
          last0 = best;
        }
        Wide cost;
        if (a == 1 && balance >= -unit) {
          I shortened = max<I>(-balance,0);
          cost = Wide(unit-shortened)*grid[1].shifted(jump[1][0],n+2);
          cost += Wide(shortened)*grid[1].shifted(jump[1][0],n);
        } else if (a == 1) {
          I width = max<I>(0, n * unit + balance + unit);
          I q = width / unit, rem = width % unit;
          cost = Wide(unit - rem) * grid[1].shifted(jump[1][0], q);
          if (rem)
            cost += Wide(rem) * grid[1].shifted(jump[1][0], q + 1);
        } else if (pure)
          continue;
        else
          cost = Wide(u[a] - u[a + 1]) * best;
        gain += cost - last[a];
        last[a] = cost;
      }
      if (gain < 0 || strip < 0)
        return 1;
      totals[m] += events[2] * gain - events[3] * strip;
    }
  }
  std::memcpy(output, totals, sizeof(totals));
  return 0;
}
