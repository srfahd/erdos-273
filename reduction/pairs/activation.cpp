// Input: the two tables printed by reduction/pairs/cell.cpp, stdout first.
#include <algorithm>
#include <cassert>
#include <iostream>
#include <limits>
#include <map>
#include <numeric>
#include <tuple>
#include <vector>
using namespace std;
using I = long long;
using W = __int128;
constexpr I B = 176400, C = 10000000000000LL, U = 100000000000000000LL;
constexpr I M = 9000000000LL, Q = M / (2 * 11 * 13 * 17);
constexpr int K = 25;
constexpr I target = 710395112463450LL; // in units 10^-17
constexpr I cutoff = 145000000;         // 1.45 * 10^-9
vector<bool> prime(M / 2 + 1, true);
vector<int> ps;
I up(W x, W y) {
  assert(x >= 0 && y > 0);
  W z = (x + y - 1) / y;
  assert(z <= numeric_limits<I>::max());
  return z;
}
pair<I, I> cap(int j) {
  const int c[] = {148, 149, 152, 147, 161, 159, 157, 160};
  if (j < 8)
    return {c[j], 100};
  return {20, 13};
}
map<I, I> direct;
map<I, vector<pair<int, I>>> table;
map<I, int> early;
I omitted = U;
void init() {
  for (int i = 0; i < 180; ++i) {
    I g, v;
    cin >> g >> v;
    direct[g] = up(W(v) * U, 60000 * B);
  }
  map<I, tuple<I, I, I>> prices;
  I g, d;
  while (cin >> g >> d) {
    I b = 0, z[2] = {};
    for (int i = 0; i < 6; i++) {
      I v;
      cin >> v;
      int wt[] = {10000, 0, 8700, 9784, 9570, 8708};
      I w = v * wt[i];
      b = max(b, w);
      z[i % 2] += w;
    }
    prices[g] = {b, max(z[0], z[1]) - b, 10000 * d};
  }
  assert(prices.size() == 135 && direct.size() == 180);
  vector<I> xs = {1};
  for (I p : {2, 3, 5, 7}) {
    int n = xs.size();
    for (int i = 0; i < n; ++i)
      for (I x = xs[i] * p; x <= C; x *= p)
        xs.push_back(x);
  }
  sort(xs.begin(), xs.end());
  int n = xs.size();
  vector<pair<int, int>> steps;
  for (I p : {2, 3, 5, 7}) {
    int j = 0;
    for (int i = 0; i < n; i++)
      if (xs[i] % p == 0) {
        while (xs[i] / p > xs[j])
          ++j;
        steps.emplace_back(i, j);
      }
  }
  vector<int> t(n), best(n);
  for (I r = 1; r < 105; r++)
    if (gcd(r, 105LL) == 1) {
      for (int i = 0; i < n; i++)
        t[i] = gcd(2 * xs[i] * r + 1, 105LL) == 1;
      int L = 0;
      for (int i = 0; i < n && xs[i] <= Q / 101; i++) {
        L += t[i];
        auto &u = early[xs[i]];
        u = max(u, L);
      }
      for (auto [i, j] : steps)
        t[i] += t[j];
      for (int i = 0; i < n; i++)
        best[i] = max(best[i], t[i]);
    }
  map<I, int> id;
  for (int i = 0; i < n; i++)
    id[xs[i]] = i;
  vector<I> m(n);
  for (I x : xs)
    if (3 * x <= C) {
      auto [a, b, d] = prices.at(gcd(x, B));
      omitted -= 8 * U / (35 * x);
      m[id.at(3 * x)] += up(W(8) * U * a, W(35) * x * d);
      I t = x;
      while (t % 3 == 0)
        t /= 3;
      m[id.at(t)] += up(W(8) * U * b, W(35) * x * d);
    }
  assert(omitted > 0);
  for (I h : xs) {
    if (h > Q / 101)
      break;
    map<int, I> l;
    for (int i = 0; i < n; i++)
      if (xs[i] % h == 0)
        l[best[i]] += m[i];
    for (auto [k, w] : l)
      table[h].emplace_back(k, w);
  }
}
I prob[K + 1] = {U}; // upper tails of Omega(Y)
map<tuple<I, int, int>, I> cache;
int q;
I average(I h, int D, int A) {
  auto &v = cache[{h, D, A}];
  if (v != 0)
    return v;
  int i = K;
  W s = W(omitted) * U;
  int L = early.at(h);
  for (auto [k, w] : table.at(h)) {
    while (i) {
      I N = I(D) << (i - 1), T = A + i - 1, J = min(N, 1 + T * (T + 1) / 2);
      if (20 * (J * k + (N - J) * min(k, L)) <= 7LL * (q - 1))
        break;
      --i;
    }
    s += W(prob[i]) * w;
  }
  return (v = up(s, U));
}
I hits, extra;
vector<I> large;
void walk(I m, int i, int k, I price, I h, int D, int A, I ordinary) {
  if (k >= 3 && prime[m / 2]) {
    hits++;
    I improved = 2 * h * average(h, D, A);
    I val = up(W(price) * min(improved, ordinary), W(U) * m);
    if (val > cutoff) {
      extra += val - cutoff;
      large.push_back(val);
    }
  }
  for (int j = i; j < ps.size() && ps[j] < q; j++) {
    I p = ps[j], t = m * p;
    if (t > M)
      break;
    W check = t;
    for (int r = k + 1; r < 3; r++)
      check *= p;
    if (check > M)
      break;
    auto [a, b] = cap(j);
    I next = up(W(price) * a, b);
    for (int r = 1; t <= M; t *= p, r++)
      walk(t, j + 1, k + 1, next, h, D * (r + 1), A + r, ordinary);
  }
}
int main() {
  init();
  cout << "omitted " << omitted << endl;
  // Bit j stores primality of 2j+1. Segment the sieve for locality.
  constexpr I block = 1 << 19;
  for (I lo = 0; lo <= M / 2; lo += block) {
    I hi = min(M / 2, lo + block - 1);
    for (I p = 3; p * p / 2 <= hi; p += 2)
      if (prime[p / 2]) {
        I j = p * p / 2;
        if (j < lo)
          j += (lo - j + p - 1) / p * p;
        for (; j <= hi; j += p)
          prime[j] = false;
      }
  }
  for (I p = 11; p <= Q; p += 2)
    if (prime[p / 2])
      ps.push_back(p);
  assert(ps[7] == 37);
  cout << "primes " << ps.size() << endl;
  for (int j = 0; j < ps.size(); j++) {
    q = ps[j];
    auto [a, b] = cap(j);
    if (q > 97) {
      cache.clear();
      for (auto &[h, _] : table) {
        I x = 2 * h * q;
        if (x * 11 * 13 * 17 > M)
          break;
        I ordinary = direct.at(gcd(2 * h, 6 * B));
        for (; x * 11 * 13 * 17 <= M; x *= q)
          walk(x, 0, 0, up(W(U) * a, b), h, 1, 0, ordinary);
      }
    }
    I H = up(W(U) * q, q - 1);
    for (int r = 1; r <= K; r++) {
      I next = prob[r] + up(H, q);
      prob[r] =
          up(W(prob[r]) * (b * q - a) * q + W(H) * a * (q - 1), W(b) * q * q);
      H = next;
    }
  }
  cout << "candidates " << hits << " above_cutoff " << large.size()
       << " excess " << extra << endl;
  sort(large.begin(), large.end(), greater<I>());
  I n = 0, z = 0;
  while (n < large.size() && z + large[n] <= target)
    z += large[n++];
  if (n == large.size()) {
    I t = (target - z) / cutoff;
    z += t * cutoff;
    n += t;
  }
  cout << "excluded_through " << n << " sum " << z << " gap " << target - z
       << endl;
}
