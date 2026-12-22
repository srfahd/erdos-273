#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <fstream>
#include <limits>
#include <map>
#include <numeric>
#include <vector>
using namespace std;
using I = long long;
using W = __int128;
constexpr I U = 10000000000000000LL;
// Only coefficients through z^(K-1) are needed.
constexpr int K = 25;
#ifndef MAX_PRIME
#define MAX_PRIME 997
#endif
constexpr int Q = MAX_PRIME;
#ifndef SMOOTH
#define SMOOTH 10000000000LL
#endif
#ifndef SCREEN
#define SCREEN 6000
#endif
constexpr I cap = SMOOTH;
constexpr int screen = SCREEN;
I asint(W x) {
  assert(x >= 0 && x <= numeric_limits<I>::max());
  return I(x);
}
I up(W x, W y) {
  assert(y > 0 && x >= 0);
  return asint((x + y - 1) / y);
}
using Law = array<I, K>;
struct Prime {
  int p, a, b;
  Law mass;
};
vector<Prime> primes;
void setup() {
  vector<bool> ok(Q + 1, true);
  for (int p = 2; p <= Q; p++)
    if (ok[p]) {
      for (int i = p * p; i <= Q; i += p)
        ok[i] = false;
      if (p <= 7)
        continue;
      int a = 20, b = 13;
      if (p <= 37) {
        a = map<int, int>{{11, 148}, {13, 149}, {17, 152}, {19, 147},
                          {23, 161}, {29, 159}, {31, 157}, {37, 160}}
                .at(p);
        b = 100;
      }
      Law z{};
      z[0] = up(W(U) * (b * p - a), b * p);
      z[1] = up(W(U) * a * (p - 1), b * p * p);
      for (int j = 2; j < K; j++)
        z[j] = up(z[j - 1], p);
      primes.push_back({p, a, b, z});
    }
}
Law convolve(const Law &A, const Law &B) {
  Law z{};
  for (int r = 0; r < K; r++) {
    W x = 0;
    for (int i = 0; i <= r; i++)
      x += W(A[i]) * B[r - i];
    z[r] = up(x, U);
  }
  return z;
}
// b/den = beta, a/den = alpha - beta.
struct Price {
  I b, a, den;
};
map<int, Price> row;
struct Node {
  I n, v, scalar = 0, rows = 0;
};
vector<Node> nodes;
vector<pair<int, int>> steps;
I lostS, lostR;
void build(const char *file) {
  ifstream f(file);
  assert(f);
  int g, den;
  while (f >> g >> den) {
    I parity[2] = {}, best = 0;
    constexpr int wt[6] = {10000, 0, 8700, 9784, 9570, 8708};
    for (int j = 0; j < 6; j++) {
      int v;
      f >> v;
      assert(f && v >= 0 && 6 * v <= den);
      I x = I(v) * wt[j];
      best = max(best, x);
      parity[j % 2] += x;
    }
    row[g] = {best, max(parity[0], parity[1]) - best, I(den) * 10000};
  }
  assert(row.size() == 135);

  vector<pair<I, I>> list{{1, 1}};
  for (int p : {2, 3, 5, 7}) {
    vector<pair<I, I>> result;
    for (auto [n, m] : list)
      for (int e = 0; n <= cap; n *= p, e++)
        result.emplace_back(n, m * (e + 1));
    list.swap(result);
  }
  sort(list.begin(), list.end());
  map<I, int> id;
  lostS = up(W(35) * U, 16);
  lostR = up(W(175) * U, 48);
  for (auto [n, v] : list) {
    id[n] = nodes.size();
    nodes.push_back({n, v, up(W(4) * U, 35 * n), 0});
    lostS -= asint(W(4) * U * v / (35 * n));
  }
  for (auto [n, v] : list)
    if (3 * n <= cap) {
      auto w = row.at(gcd(n, 176400LL));
      I t = n;
      while (t % 3 == 0)
        t /= 3;
      nodes[id.at(3 * n)].rows += up(W(8) * U * w.b, W(35) * n * w.den);
      nodes[id.at(t)].rows += up(W(8) * U * w.a, W(35) * n * w.den);
      lostR -= asint(W(4) * U * nodes[id.at(3 * n)].v / (35 * n));
    }
  assert(lostS >= 0 && lostR >= 0);
  for (int p : {2, 3, 5, 7})
    for (auto [n, v] : list)
      if (n * p <= cap)
        steps.emplace_back(id.at(n), id.at(p * n));
}
#ifndef FERMAT
#define FERMAT 1000000000000LL
#endif
bool possible(I n) {
  for (int p : {3,  5,  7,  11, 13, 17, 19, 23, 29, 31, 37, 41,
                43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97})
    if (n % p == 0)
      return false;
  if (n > FERMAT)
    return true;
  I x = 2, y = 1;
  for (I t = n - 1; t; t >>= 1) {
    if (t & 1)
      y = W(x) * y % n;
    x = W(x) * x % n;
  }
  return y == 1;
}

using Grid = vector<I>;
// Denominator q^2(q-1). The last unit covers e>=3.
Grid table(int q, I tag) {
  Grid v(nodes.size());
  if (!tag)
    return v;
  for (int i = 0; i < v.size(); i++) {
    W m = W(2) * nodes[i].n * q * tag;
    bool first = m >= numeric_limits<I>::max() || possible(I(m) + 1);
    bool second = m * q >= numeric_limits<I>::max() || possible(I(m * q) + 1);
    v[i] = (q - 1) * (q * int(first) + int(second)) + 1;
  }
  for (auto [i, j] : steps)
    v[j] += v[i];
  return v;
}

struct Moments {
  array<I, K + 1> w{}, r{}, u{};
  Moments(Law f) {
    for (int k = K - 1; k >= 2; k--) {
      I a = up(f[k], k * (k - 1) / 2);
      w[k] = w[k + 1] + a;
      r[k] = r[k + 1] + a * k;
      u[k] = u[k + 1] + a * k * (k - 1);
    }
  }
  W pay(I A, I B, I C) const {
    int k = 2;
    if (A + (K - 1) * (B + (K - 2) * C) <= 0)
      return 0;
    while (A + k * (B + (k - 1) * C) <= 0)
      k++;
    return W(A) * w[k] + W(B) * r[k] + W(C) * u[k];
  }
};
struct Tag {
  I v;
  Law event;
  Grid z;
};
struct Result {
  I scalar, rows;
};
Result stage(int index, const vector<Law> &prefix) {
  int q = primes[index].p;
  I L = I(q) * q * (q - 1);
  auto base = table(q, 1);
  vector<W> bill(nodes.size());
  for (int i = 0; i < base.size(); i++) {
    base[i] = 20 * base[i] - 7 * L;
    bill[i] = W(max(0LL, base[i])) * prefix[index][0];
  }
  auto add = [&](const Tag &x, const Tag &y, const Law &mass, bool same) {
    Moments s(mass);
    auto z = table(q, same ? 0 : x.v * y.v);
    for (int i = 0; i < z.size(); i++)
      bill[i] += s.pay(base[i], 10 * (x.z[i] + y.z[i]), 10 * z[i]);
  };

  vector<vector<Tag>> tags(index);
  Law extra{};
  for (int j = 0; j < index; j++) {
    auto &pr = primes[j];
    for (I v = pr.p, e = 1; v <= screen; v *= pr.p, e++) {
      auto event = pr.mass;
      fill(event.begin(), event.begin() + e, 0);
      tags[j].push_back({v, event, table(q, v)});
    }
    assert(!tags[j].empty());
  }
  Law suffix{U};
  for (int j = index - 1; j >= 0; j--) {
    Law omit = convolve(prefix[j], suffix);
    auto &pr = primes[j];
    Law surplus{};
    for (int k = tags[j].size() + 1; k < K; k++)
      surplus[k] = (k - I(tags[j].size())) * pr.mass[k];
    auto miss = convolve(omit, surplus);
    for (int k = 2; k < K; k++)
      extra[k] += (k - 1) * miss[k];
    auto &t = tags[j];
    for (int l = 0; l < t.size(); l++) {
      auto mass = convolve(omit, t[l].event);
      if (mass[1])
        for (int i = 0; i < base.size(); i++)
          bill[i] += W(mass[1]) * max(0LL, base[i] + 20 * t[l].z[i]);
      for (int m = 0; m < l; m++)
        add(t[l], t[m], mass, true);
    }
    Law right = suffix;
    for (int l = j - 1; l >= 0; l--) {
      auto absent = convolve(prefix[l], right);
      for (auto &x : t) {
        auto one = convolve(absent, x.event);
        for (auto &y : tags[l])
          add(x, y, convolve(one, y.event), false);
      }
      right = convolve(right, primes[l].mass);
    }
    suffix = convolve(suffix, pr.mass);
  }
  Moments excess(extra);
  W a = 0, b = 0;
  for (int i = 0; i < base.size(); i++) {
    auto &n = nodes[i];
    bill[i] += excess.pay(base[i], 20 * n.v * q * q, 10 * n.v * q * q);
    I pay = up(bill[i], 13 * L);
    a += W(n.scalar) * pay;
    b += W(n.rows) * pay;
  }
  return {up(a, U), up(b, U)};
}

static_assert(Q <= screen && screen <= 100000 && cap <= 1000000000000LL);
int main(int argc, char **argv) {
  assert(argc == 4);
  setup();
  build(argv[1]);
  vector<Law> prefix{{U}};
  I totalS = 0, totalR = 0, mean = 0, second = 0;
  W moment = U, tail = 1;
  for (int j = 0; j < K; j++)
    tail *= 3;
  for (int i = 0; i < primes.size(); i++) {
    Prime pr = primes[i];
    int p = pr.p, a = pr.a, b = pr.b;
    auto law = pr.mass;
    if (p >= 101 && p >= atoi(argv[2]) && p <= atoi(argv[3])) {
      auto cost = stage(i, prefix);
      auto err = [&](I lost, I num, I den) {
        W common = up(W(lost) * (U + mean + second), U);
        common += (num * moment * (1 + K * (K + 1) / 2) + den * tail - 1) /
                  (den * tail);
        return up(20 * common, 13 * (p - 1));
      };
      auto es = err(lostS, 35, 16), er = err(lostR, 175, 48);
      totalS += cost.scalar + es;
      totalR += cost.rows + er;
      printf("%d %lld %lld %lld %lld %.12f %.12f\n", p, cost.scalar, es,
             cost.rows, er, double(totalS) / U, double(totalR) / U);
      fflush(stdout);
    }
    prefix.push_back(convolve(prefix.back(), law));
    second +=
        up(W(U) * a, b * (p - 1) * (p - 1)) + up(W(mean) * a, b * (p - 1));
    mean += up(W(U) * a, b * (p - 1));
    moment += (moment * 2 * a + b * (p - 3) - 1) / (b * (p - 3));
  }
}
