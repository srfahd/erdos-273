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
constexpr I U = 100000000000000000LL;
// Only coefficients through z^(K-1) are needed.
constexpr int K = 28;
#ifndef MAX_PRIME
#define MAX_PRIME 997
#endif
constexpr int Q = MAX_PRIME;
#ifndef SMOOTH
#define SMOOTH 100000000000LL
#endif
#ifndef SCREEN
#define SCREEN 5000
#endif
constexpr I cap = SMOOTH;
constexpr int screen = SCREEN;
static_assert(W(6) * Q * screen * cap + 1 < numeric_limits<I>::max());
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
  I n, v;
  Price w;
};
vector<Node> nodes;
vector<pair<int, int>> steps;
I omission;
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
    vector<pair<I, I>> v;
    for (auto [n, m] : list)
      for (int e = 0; n <= cap; n *= p, e++)
        v.emplace_back(n, m * (e + (p == 3 ? 2 : 1)));
    list.swap(v);
  }
  sort(list.begin(), list.end());
  omission = up(W(U) * 175, 24);
  for (auto [n, v] : list) {
    omission -= asint(W(8) * U * v / (35 * n));
    nodes.push_back({n, v, row.at(gcd(n, 176400LL))});
  }
  assert(omission >= 0);
  for (int p : {2, 3, 5, 7}) {
    int j = 0;
    for (int i = 0; i < nodes.size() && nodes[i].n * p <= cap; i++) {
      while (nodes.at(j).n < nodes[i].n * p)
        ++j;
      assert(nodes[j].n == nodes[i].n * p);
      steps.emplace_back(i, j);
    }
  }
}
bool possible(I n) {
  // n=2dq+1>97.
  for (int p : {3,  5,  7,  11, 13, 17, 19, 23, 29, 31, 37, 41,
                43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97})
    if (n % p == 0)
      return false;
  I x = 2, y = 1;
  for (I t = n - 1; t; t >>= 1) {
    if (t & 1)
      y = W(x) * y % n;
    x = W(x) * x % n;
  }
  return y == 1;
}
struct Value {
  I z, a;
};
// Costs in units of 1/[q^2(q-1)]. Tag 1 is the base, tag 0 the unscreened
// group.
vector<Value> table(int q, I tag) {
  vector<Value> v;
  for (auto &node : nodes) {
    I n = node.n;
    if (tag == 0) {
      I t = n;
      int count = 2;
      while (t % 3 == 0)
        t /= 3, count++;
      v.push_back({node.v * q * q, node.v / count * q * q});
    } else {
      I t = 2 * n * q * tag;
      auto score = [&](I x) {
        bool first = possible(x + 1);
        bool second =
            x > (numeric_limits<I>::max() - 1) / q || possible(x * q + 1);
        return (q - 1) * (q * int(first) + int(second)) + 1;
      };
      I a = n % 3 == 0 ? 0 : score(t);
      I b = score(3 * t);
      v.push_back({a + b, a});
    }
  }
  if (tag)
    for (auto [i, j] : steps) {
      v[j].z += v[i].z;
      v[j].a += v[i].a;
    }
  return v;
}
// Suffix sums of the same rounded weight and of that weight times the count.
struct Suffix {
  array<I, K + 1> w{}, r{};
  Suffix(const Law &z) {
    for (int k = K - 1; k >= 1; k--) {
      I weight = up(z[k], k);
      w[k] = w[k + 1] + weight;
      r[k] = r[k + 1] + k * weight;
    }
  }
  W pay(I u, I v) const {
    if (u + (K - 1) * v <= 0)
      return 0;
    int j = u >= 0 ? 1 : 1 + (-u) / v;
    return W(u) * w[j] + W(v) * r[j];
  }
};
struct Bill {
  W z, a;
};
I stage(int index, const vector<Law> &prefix) {
  int q = primes[index].p;
  I L = I(q) * q * (q - 1);
  auto base = table(q, 1);
  vector<Bill> bill;
  for (auto &v : base) {
    v.z = 20 * v.z - 7 * L;
    v.a = 20 * v.a - 7 * L;
    bill.push_back({W(prefix[index][0]) * max(0LL, v.z),
                    W(prefix[index][0]) * max(0LL, v.a)});
  }
  auto add = [&](I tag, const Law &mass) {
    Suffix sum(mass);
    auto v = table(q, tag);
    for (int j = 0; j < nodes.size(); j++) {
      bill[j].z += sum.pay(base[j].z, 20 * v[j].z);
      bill[j].a += sum.pay(base[j].a, 20 * v[j].a);
    }
  };
  Law suffix{U}, other{};
  for (int i = index - 1; i >= 0; i--) {
    auto &pr = primes[i];
    Law omit = convolve(prefix[i], suffix);
    suffix = convolve(suffix, pr.mass);
    array<int, K> power{};
    power[0] = 1;
    for (int e = 1; e < K; e++)
      power[e] =
          power[e - 1] > screen / pr.p ? screen + 1 : power[e - 1] * pr.p;
    // At exponent e, joint[k] bounds P(T_p >= e and Omega(Y) = k).
    Law joint{};
    for (int e = K - 1; e >= 1; e--) {
      for (int k = e; k < K; k++)
        joint[k] += up(W(omit[k - e]) * pr.mass[e], U);
      if (power[e] > screen) {
        for (int k = e; k < K; k++)
          other[k] += joint[k];
      } else
        add(power[e], joint);
    }
  }
  add(0, other);
  I result = 0;
  for (int i = 0; i < nodes.size(); i++) {
    auto [s, v, w] = nodes[i];
    W numerator = bill[i].z * w.b + bill[i].a * w.a;
    result += up(8 * numerator, W(35) * s * w.den * 13 * L);
  }
  return result;
}
int main(int argc, char **argv) {
  assert(argc == 2);
  setup();
  build(argv[1]);
  vector<Law> prefix{{U}};
  I total = 0, budget = 0;
  I mean = U;
  W moment = U, tail = 1;
  for (int e = 0; e < K; e++)
    tail *= 3;
  for (int i = 0; i < primes.size(); i++) {
    auto [p, a, b, law] = primes[i];
    if (p >= 101) {
      I pay = stage(i, prefix);
      I loss = up(W(10) * (up(W(omission) * mean, U) +
                           up(W(175) * (K + 1) * moment, 24 * tail)),
                  13 * (p - 1));
      total += pay + loss;
      budget += loss;
      printf("%d %lld %lld %lld %.14f\n", p, pay, loss, total,
             double(total) / U);
      fflush(stdout);
    }
    prefix.push_back(convolve(prefix.back(), law));
    mean += up(W(U) * a, b * (p - 1));
    moment += (moment * 2 * a + b * (p - 3) - 1) / (b * (p - 3));
  }
  if (Q == 997 && cap == 100000000000LL && screen == 5000)
    assert(total < 14 * (U / 10000));
  printf("omissions %lld total %lld / %lld\n", budget, total, U);
}
