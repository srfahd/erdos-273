// Specialized to p=5, q=7, r=11, target=0. Build with
// clang++ -O3 -ftrapv -std=c++17 -shared -fPIC special.cpp -o special.so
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

template<bool shared>
int compute(int d5, int d7, int d11, const int *labels, int rows,
                     const I *events, I *output, int m70, int m210) {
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
    // Two targets may share a digit. In that case the first unit
    // of suppression removes both before touching ordinary targets.
    auto band = [&]() -> Wide {
      I slack = max<I>(0, -balance);
      if (shared && slack <= unit) {
        return Wide(unit - slack) * grid[1].shifted(jump[1][0], n + 2)
             + Wide(slack) * grid[1].shifted(jump[1][0], n);
      }
      I width = max<I>(0, (n + I(shared)) * unit - slack);
      I q = width / unit, rem = width % unit;
      Wide val = Wide(unit - rem) * grid[1].shifted(jump[1][0], q);
      if (rem)
        val += Wide(rem) * grid[1].shifted(jump[1][0], q + 1);
      return val;
    };
    for (int a = 1; a < 8; ++a) {
      if (shared && a == 1) {
        last[a] = band();
      } else {
        if (shared)
          grid[a].add(jump[1][0]);
        I best = grid[a].add(jump[1][0]);
        last[a] = Wide(u[a] - u[a + 1]) * best;
      }
      totals[m70] += events[2] * last[a];
    }
    if (!shared) {
      last[0] = Wide(u[1]) * grid[0].shifted(jump[1][0], 1);
      totals[m70] += events[2] * last[0];
    }
    for (int m = 0; m < count; ++m) {
      if(m==m70||m==m210)continue;
      auto r = labels + 5 * m;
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
          ++n;
        else if (!pure)
          best = grid[a].add(jump[i][j]);
        if (a == 0) {
          // With only labels coprime to five every rank coincides with rank
          // zero.
          strip = Wide(best - last0) * L;
          last0 = best;
        }
        Wide cost;
        if (a == 1 && (n || shared)) {
          cost = band();
        } else if (pure)
          continue;
        else
          cost = Wide(u[a] - u[a + 1]) * best;
        if (!shared && a == 0) cost += Wide(u[1])*(grid[0].shifted(jump[1][0],1)-best);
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

extern "C" int price(int d5, int d7, int d11, const int *labels, int rows,
                     const I *events, I *output, int m70, int m210) {
  return compute<false>(d5, d7, d11, labels, rows, events, output, m70, m210);
}

extern "C" int shared_price(int d5, int d7, int d11, const int *labels, int rows,
                     const I *events, I *output, int m70, int m210) {
  return compute<true>(d5, d7, d11, labels, rows, events, output, m70, m210);
}
