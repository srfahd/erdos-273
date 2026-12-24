// Build with -std=c++17 -O3 and assertions enabled.
#include <algorithm>
#include <array>
#include <bitset>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
#ifdef NDEBUG
#error Enable assertions
#endif
using namespace std;
namespace {
constexpr int N = 720;
constexpr int base[] = {4, 6, 10, 12, 16, 18, 30, 36, 40, 60, 72, 180, 240};
constexpr int extra[] = {4, 6, 10, 16, 18, 30, 40, 48, 60, 90, 144, 360};
using Set = bitset<N>;
using Columns = array<Set, 7>;
array<vector<Set>, N + 1> cells;
array<int, 13> phase;
enum Test { Gaps, Fixed, Full, Optional };
Test task;
uint64_t nodes, columns;

int hits(const Set &x, const Set &y) {
  return static_cast<int>((x & y).count());
}
int maximum(const Set &x, int d) {
  int best = 0;
  for (auto &c : cells[d]) {
    best = max(best, hits(x, c));
    if (best == N / d)
      break;
  }
  return best;
}
// A value not used before can be sent to the least unused sibling.
bool canonical(int n, int a) {
  for (int p : {2, 3, 5})
    for (int h = 2 * p; base[n] % h == 0; h *= p) {
      int l = h / p, parent = a % l, digit = a % h / l;
      bool seen[5] = {};
      for (int j = 0; j < n; ++j)
        if (phase[j] >= 0 && base[j] % h == 0 && phase[j] % l == parent)
          seen[phase[j] % h / l] = true;
      if (!seen[digit])
        for (int j = 0; j < digit; ++j)
          if (!seen[j])
            return false;
    }
  return true;
}
int target(int gaps, int singles) {
  if (task == Fixed)
    return 1042;
  if (task == Full)
    return 5040 - 3577;
  if (task == Optional)
    return 5040 - 3783;
  if (gaps == 248 && singles == 427)
    return 871;
  if (gaps == 247 && singles == 429)
    return 888;
  if (gaps == 250 && singles == 423)
    return 892;
  if (singles == 375)
    return 1017;
  return 900;
}
// budget = current number of non-singletons less the target lower bound.
void extend(int k, int used, const Columns &gap, const Columns &single,
            int budget) {
  ++columns;
  if (k == 12) {
    assert(budget >= 0);
    return;
  }
  const int lim = min(7, used + 1);
  int residual = budget;
  for (int j = k + 1; j < 12; ++j) {
    int gain = 0;
    for (int z = 0; z < lim; ++z)
      gain = max(gain, maximum(gap[z], extra[j]));
    residual -= gain;
  }
  int d = extra[k];
  if (residual >= N / d)
    return;
  for (int z = 0; z < lim; ++z)
    for (auto &cell : cells[d]) {
      int gain = hits(gap[z], cell);
      if (residual >= gain)
        continue;
      int diff = hits(single[z], cell) - gain;
      if (residual + diff >= 0)
        continue;
      Columns g = gap, s = single;
      s[z] = (s[z] & ~cell) | (g[z] & cell);
      g[z] &= ~cell;
      extend(k + 1, max(used, z + 1), g, s, budget + diff);
    }
  if (task == Optional && residual < 0)
    extend(k + 1, used, gap, single, budget);
}
void search(int n, const Set &gap, const Set &single, int limit) {
  ++nodes;
  if (n == 6) {
    limit = target(gap.count(), single.count());
    if (task == Gaps &&
        find(phase.begin(), phase.begin() + 6, -1) != phase.begin() + 6)
      limit = max(limit, 900);
  }
  const bool once = (task == Full || task == Optional);
  int budget = 7 * (once ? N - int(single.count()) : int(gap.count())) - limit;
  int residual = budget;
  for (int j = n + 1; j < 13; ++j)
    residual -= 7 * maximum(gap, base[j]);
  for (int d : extra)
    residual -= maximum(gap, d);
  if (n == 13) {
    if (residual >= 0)
      return;
    assert(once);
    Columns g, s;
    g.fill(gap);
    s.fill(single);
    extend(0, 0, g, s, budget);
    return;
  }
  int d = base[n];
  if (residual >= 7 * N / d)
    return;
  for (int a = 0; a < d; ++a) {
    if (task == Fixed) {
      constexpr int preset[] = {0, 1, 0, 3, 3, 5, -1, 17, -1, -1, 9, -1, -1};
      if (preset[n] != -1 && preset[n] != a)
        continue;
    } else if (!canonical(n, a))
      continue;
    auto &b = cells[d][a];
    if (residual >= 7 * (hits(gap, b) - (once ? hits(single, b) : 0)))
      continue;
    phase[n] = a;
    search(n + 1, gap & ~b, (single & ~b) | (gap & b), limit);
  }
  if ((task == Optional || (task == Gaps && n < 6)) && residual < 0) {
    phase[n] = -1;
    search(n + 1, gap, single, limit);
  }
}
} // namespace
int main() {
  vector<int> all(begin(base), end(base)), admissible;
  for (int d : extra)
    all.push_back(7 * d);
  sort(all.begin(), all.end());
  for (int d = 2; d <= 5040; d += 2) {
    if (5040 % d)
      continue;
    bool prime = true;
    for (int i = 2; i * i <= d + 1; ++i)
      if ((d + 1) % i == 0)
        prime = false;
    if (prime && d >= 4)
      admissible.push_back(d);
    if (N % d == 0) {
      cells[d].resize(d);
      for (int i = 0; i < N; ++i)
        cells[d][i % d].set(i);
    }
  }
  assert(all == admissible);
  for (Test t : {Gaps, Fixed, Full, Optional}) {
    task = t;
    nodes = columns = 0;
    phase[0] = 0;
    int lim = t == Gaps ? 1017 : target(0, 0);
    search(1, ~cells[4][0], cells[4][0], lim);
    if (task == Optional || task == Gaps) {
      phase[0] = -1;
      search(1, ~Set{}, Set{}, lim);
    }
    cout << "test " << t << " verified, prefix visits " << nodes
         << ", column visits " << columns << endl;
  }
}
