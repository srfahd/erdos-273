// Lower bound on scalar charges after the fixed split profile through 113.
#include <algorithm>
#include <cassert>
#include <iostream>
#include <iterator>
#include <numeric>
#include <utility>
#include <vector>
using namespace std;
using I = long long;
using Z = __int128;
constexpr I U = 1000000000000000000LL, N = 400000000000LL;
constexpr int Q = 5040, K = 50000000, last = 151;
constexpr int p[] = {2,  3,  5,  7,  11, 13,  17,  19,  23,  29,
                     31, 37, 41, 43, 47, 53,  59,  61,  67,  71,
                     73, 79, 83, 89, 97, 101, 103, 107, 109, 113};
constexpr int a[] = {100, 100, 100, 100, 157, 162, 170, 174, 191, 193,
                     194, 212, 214, 234, 244, 268, 251, 260, 268, 268,
                     268, 268, 268, 268, 268, 268, 268, 268, 268, 268};
constexpr int b[] = {100, 100, 100, 100, 158, 164, 157, 152, 166, 193,
                     194, 228, 246, 257, 260, 265, 200, 203, 240, 240,
                     240, 240, 240, 240, 240, 240, 240, 240, 240, 240};
static_assert(size(a) == size(p) && size(b) == size(p));

int kept[Q + 1], countShell[Q + 1];
void compress() {
  constexpr int mod[] = {4,  6,  10, 12, 16, 18,  30,  36,  40,
                         60, 28, 42, 70, 72, 112, 126, 180, 210};
  constexpr int phase[] = {0,  1, 1,  6,  2,  3,   5,  9,  27,
                           17, 2, 28, 63, 46, 106, 94, 63, 23};
  bool w[Q];
  fill_n(w, Q, true);
  for (int i = 0; i < int(size(mod)); ++i)
    for (int j = phase[i]; j < Q; j += mod[i])
      w[j] = false;
  assert(count(w, w + Q, true) == 1002);
  constexpr int digits[][3] = {{2, 2, 16}, {2, 4, 16}, {2, 8, 16}, {3, 3, 9},
                               {3, 1, 9},  {5, 1, 5},  {7, 1, 7},  {2, 1, 16}};
  for (auto &[r, place, power] : digits) {
    int h = 0;
    while (h % power != place)
      h += Q / power;
    for (int j = 0; j < Q; ++j)
      if (j / place % r == 0) {
        int n = 0;
        for (int i = 0; i < r; ++i)
          n += w[(j + i * h) % Q];
        for (int i = 0; i < r; ++i)
          w[(j + i * h) % Q] = i < n;
      }
  }
  for (int j = 0; j < Q; ++j) {
    int d = gcd(j, Q);
    ++countShell[d];
    kept[d] += w[j];
  }
}

struct Node {
  int end, x;
  I mass;
};
vector<Node> nodes;
vector<pair<int, int>> keys;
// At entry the last prime p[i] occurs once if first, at least twice otherwise.
// The children extend the nondecreasing list of prime factors by one prime.
void build(I n, int i, bool first, I w) {
  int id = nodes.size();
  nodes.push_back({});
  if (n <= 2 * K)
    keys.emplace_back(n / 2, id);
  for (int j = i; j < int(size(p)); ++j) {
    int x = j == i ? (first ? b[i] : 100) : a[j], y = 100 * p[j];
    if (n * p[j] <= N)
      build(n * p[j], j, j != i, Z(w) * x / y);
    w = Z(w) * (y - x) / y;
  }
  int d = gcd(n, I(Q));
  nodes[id].mass = Z(w) * kept[d] / countShell[d];
  nodes[id].end = nodes.size();
}

// Copy the sum from a sibling to its multiple, with common suffix factors.
void merge_at(int src, int dst) {
  nodes[dst].x += nodes[src].x;
  for (int x = src + 1, y = dst + 1; y < nodes[dst].end;
       x = nodes[x].end, y = nodes[y].end) {
    assert(x < nodes[src].end);
    merge_at(x, y);
  }
}
void accumulate(int id) {
  for (int hi = id + 1; hi < nodes[id].end; hi = nodes[hi].end) {
    nodes[hi].x += nodes[id].x;
    // Skip the repeated-prime child. It is processed at the next level.
    int pos = hi + 1;
    if (pos < nodes[hi].end)
      for (int x = nodes[hi].end, y = nodes[pos].end; y < nodes[hi].end;
           x = nodes[x].end, y = nodes[y].end) {
        assert(x < nodes[id].end);
        merge_at(x, y);
      }
    accumulate(hi);
  }
}

vector<int> primes;
// Segmented sieve for 2*k*q+1. For each odd prime r != q, the first
// multiple has 2*k*q+1=m*r with 1 <= m < 2*q. Preserve the prime itself.
void mark(int q) {
  vector<pair<int, int>> steps;
  for (int r : primes) {
    if (I(r) * r > 2LL * K * q + 1)
      break;
    if (r == 2 || r == q)
      continue;
    int m = 1;
    while ((I(m) * r - 1) % (2 * q))
      m += 2;
    int k = (I(m) * r - 1) / (2 * q);
    steps.emplace_back(r, m == 1 ? k + r : k);
  }
  for (auto &t : nodes)
    t.x = 0;
  constexpr int B = 1 << 19;
  static bool live[B];
  auto it = keys.begin();
  for (int lo = 0; lo <= K; lo += B) {
    fill_n(live, B, true);
    for (auto &[r, k] : steps)
      for (; k < lo + B; k += r)
        live[k - lo] = false;
    while (it != keys.end() && it->first < lo + B) {
      nodes[it->second].x = live[it->first - lo];
      ++it;
    }
  }
  assert(it == keys.end());
}

I saturated = 0;
I minimum(int q) {
  vector<I> hist(q + 1);
  Z excess = 0;
  for (auto &t : nodes) {
    hist[min(t.x, q)] += t.mass;
    excess += Z(t.mass) * max(0, t.x - q);
  }
  // At c=q/(q-t) pay (x-t)_+/(q-t). Sweep all breakpoints.
  I active = 0;
  Z best = 0;
  int winner = -1;
  for (int t = q - 1; t >= 0; --t) {
    active += hist[t + 1];
    excess += active;
    if (winner == -1 || excess * (q - winner) < best * (q - t)) {
      best = excess;
      winner = t;
    }
  }
  I value = best / (q - winner);
  saturated += hist[q];
  cout << q << ' ' << winner << ' ' << value << " " << hist[q] << " "
       << saturated << '\n';
  return value;
}

int main() {
  compress();
  build(2, 0, true, U / 2);
  sort(keys.begin(), keys.end());
  cout << "states " << nodes.size() << "\nq t floor saturated cumulative\n";
  constexpr int bound = 320000;
  static_assert(I(bound) * bound > 2LL * K * last + 1);
  vector<bool> composite(bound + 1);
  for (int r = 2; r <= bound; ++r)
    if (!composite[r]) {
      primes.push_back(r);
      for (int i = r + r; i <= bound; i += r)
        composite[i] = true;
    }
  I sum = 0;
  for (int q : primes)
    if (127 <= q && q <= last) {
      mark(q);
      accumulate(0);
      sum += minimum(q);
    }
  cout << "sum " << sum << " / " << U << '\n';
  assert(sum > 391614828398307LL && saturated > 391614828398307LL);
}
