#include <algorithm>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <initializer_list>
#include <map>
#include <numeric>
#include <vector>
using namespace std;
using I = long long;
using W = __int128;
constexpr I U = 1000000000000000000LL;
constexpr I H = 100000000;
constexpr I CUT = 10000000000000000LL;
constexpr int ps[] = {2,  3,  5,  7,  11, 13,  17,  19,  23, 29,
                      31, 37, 41, 43, 47, 53,  59,  61,  67, 71,
                      73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131};
constexpr int as[] = {100, 100, 100, 100, 157, 162, 170, 174, 191, 193,
                      194, 212, 214, 234, 244, 268, 251, 260, 268, 268,
                      268, 268, 268, 268, 268, 268, 268, 268, 268, 268, 268, 268};
constexpr int bs[] = {100, 100, 100, 100, 158, 164, 157, 152, 166, 193,
                      194, 228, 246, 257, 260, 265, 200, 203, 240, 240,
                      240, 240, 240, 240, 240, 240, 240, 240, 240, 240, 240, 240};
constexpr I N = 400000000000LL;
struct Cell {
  I n, w, h, x, y;
};
vector<Cell> V;
int endq;
// Enumerate even n. Both probabilities are rounded down in U units.
// w is the point mass, h is the probability that n divides the valuation
// product.
void build(int i, I n, I w, I h) {
  if (i == endq) {
    V.push_back({n, w, h, 0, 0});
    return;
  }
  I p = ps[i], a = as[i], b = bs[i];
  if (i)
    build(i + 1, n, W(w) * (100 * p - a) / (100 * p), h);
  for (int e = 1; n <= N / p; e++) {
    n *= p;
    I d = e == 1 ? a : e == 2 ? b : 100;
    w = W(w) * d / (100 * p);
    h = W(h) * d / (100 * p);
    I t = e == 1 ? b : 100;
    build(i + 1, n, W(w) * (100 * p - t) / (100 * p), h);
  }
}
bool composite(I n) {
  for (int p : ps)
    if (p <= 127 && n % p == 0 && n != p)
      return true;
  for (int p : {67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127})
    if (p <= 127 && n % p == 0 && n != p)
      return true;
  I x = 2, y = 1;
  for (I t = n - 1; t; t >>= 1) {
    if (t & 1)
      y = (W)x * y % n;
    x = (W)x * x % n;
  }
  return y != 1;
}
constexpr int K = 50;
constexpr int LAST = 131;
// Charge the first digit by a six-row policy. Here V is the filtered
// even-divisor table, so r.n = 2*T and the second lookup uses 6*T.
void transport(I p, I a, I R) {
  const I D = 100 * p;
  vector<I> A, B;
  for (I i = 1; i <= K; i++) {
    if (i % 3 && !composite(2 * i * p + 1))
      A.push_back(i);
    if (!composite(6 * i * p + 1))
      B.push_back(i);
  }
  I credit = 0;
  // Each pair (d,i) is a real label for i>0. A negative i=-g pools
  // untracked labels only within that shell, separately for d=2,6.
  map<pair<I, I>, map<I, I>> tags;
  for (auto &r : V) {
    I t = r.n / 2;
    if (6 * t > N)
      break;
    auto count = [&](I n) {
      auto it = lower_bound(V.begin(), V.end(), n,
                            [](const Cell &s, I k) { return s.n < k; });
      assert(it != V.end() && it->n == n && it->x % (R / p) == 0);
      return it->x / (R / p);
    };
    I z = count(6 * t);
    I left = a * z - p * (a - 100);
    if (left <= 0)
      continue;
    I t0 = t;
    while (t0 % 3 == 0)
      t0 /= 3;
    I za = count(2 * t0);
    I la = max(0LL, a * za - p * (a - 100));
    assert(z >= za);
    credit += I(W(2 * r.w) * (left + 2 * la) / (6 * D));
    I g = gcd(t, 840LL);
    for (I d : {6, 2}) {
      I due = d == 6 ? left - la : la;
      assert(due <= a * (d == 6 ? z - za : za));
      auto pay = [&](I key, I amount) {
        tags[{d, key}][g] +=
            I((W(2 * (r.w + (p <= 103 ? 64 : 72))) * amount + D - 1) / D);
      };
      for (I i : (d == 6 ? B : A)) {
        if (!due)
          break;
        if (t % i == 0) {
          I amount = min(a, due);
          pay(i, amount);
          due -= amount;
        }
      }
      if (due)
        pay(-g, due);
    }
  }
  printf("%lld %zu\n", credit, tags.size());
  for (const auto &[label, cells] : tags) {
    printf("%lld %lld %zu", label.first, label.second, cells.size());
    for (const auto &[g, w] : cells)
      printf(" %lld %lld", g, w);
    putchar('\n');
  }
}

map<int, I> shell, remaining;
void printwide(W x) {
  if (x >= 10)
    printwide(x / 10);
  putchar('0' + int(x % 10));
}
// Raw fee = infinite linear expectation minus the two credits printed as sub/U.
// The cumulative lower bounds by gcd shell give a further survivor discount.
void stage(int j) {
  endq = j;
  V.clear();
  build(0, 1, U, U);
  sort(V.begin(), V.end(), [](auto &a, auto &b) { return a.n < b.n; });
  I p = ps[j], a = as[j], b = bs[j];
  I k = p;
  while (k <= H / p)
    k *= p;
  I R = k * (p - 1);
  W sub = 0;
  I D = 10000 * p * R;
  for (auto &r : V) {
    r.x = R / p;
    r.y = k;
    if (r.n <= CUT / p && composite(r.n * p + 1))
      r.x = 0;
    for (I t = p * p; t <= H && r.n <= CUT / t; t *= p)
      if (composite(r.n * t + 1))
        r.y -= R * p / t;
    sub += W(r.h) * (a * (100 * p * (R / p - r.x) + b * (k - r.y))) / D;
  }
  // Sum over even divisors by accumulating adjacent prime-power cells.
  for (int i = 0; i < j; i++) {
    I q = ps[i];
    size_t l = 0;
    for (auto &r : V) {
      I e = r.n * q;
      if (e > N)
        break;
      while (l < V.size() && V[l].n < e)
        l++;
      assert(l < V.size());
      assert(V[l].n == e);
      V[l].x += r.x;
      V[l].y += r.y;
    }
  }
  I sum = 0;
  for (auto &r : V) {
    I x = a * r.x, y = b * r.y, c = (a - 100) * R, d = (b - 100) * R;
    sub += W(r.w) * (p * 100 * min(x, c) + a * min(y, d)) / D;
    W z = W(r.w) * (p * 100 * max(0LL, x - c) + a * max(0LL, y - d)) / D;
    assert(z >= 0 && z < U);
    I g = gcd(r.n, 5040LL);
    shell[g] += I(z);
    remaining[g] += p > LAST ? I(z) : I(W(r.w) * (a * max(0LL, y - d)) / D);
    sum += I(z);
  }
  printf("%lld %lld %lld ", p, a, b);
  printwide(sub);
  printf(" %lld\n", sum);
  if (p <= LAST)
    transport(p, a, R);
  else
    puts("0 0");
  for (auto [g, w] : shell)
    printf("%d %lld %lld\n", g, w, remaining[g]);
  printf("END\n");
  fflush(stdout);
}
#ifndef STAGE_LIBRARY
int main(int argc, char **argv) {
  assert(argc == 2 && atoi(argv[1]) >= 4 && atoi(argv[1]) <= 31);
  stage(atoi(argv[1]));
}
#endif
