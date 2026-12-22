#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <limits>
#include <map>
#include <numeric>
#include <utility>
#include <vector>
using namespace std;
using I = long long;
using W = __int128;
constexpr I U = 100000000000000000LL;
constexpr int S = 23;
constexpr int M = 4000000, Qmax = 601, bound = 50000000;
vector<bool> isp;
struct Tag {
  int p, h, e;
};
struct Dim {
  int p, a, b, cap, r;
};
struct Node {
  W n;
  I h;
};
vector<Dim> dim;
vector<Tag> tags;
vector<Node> nodes;
vector<pair<int, int>> steps;
map<int, I> cost;
I up(W x, W y) {
  assert(x >= 0 && y > 0);
  W z = (x + y - 1) / y;
  assert(z <= numeric_limits<I>::max());
  return (I)z;
}
int power(int p, int N) {
  int r = 1;
  while (r <= N / p)
    r *= p;
  return r;
}
pair<int, int> cap(int p) {
  if (p <= 7)
    return {1, 1};

  if (p == 11)
    return {5, 3};
  if (p == 13)
    return {19, 10};
  if (p == 17)
    return {7, 4};
  if (p == 19)
    return {16, 9};
  if (p <= 31)
    return {21, 10};
  if (p <= 41)
    return {12, 5};
  if (p <= 53)
    return {11, 4};
  return {3, 1};
}
// Nodes hold the small part and an upper bound on its probability in U units.
// The list is ordered by mixed-radix valuation index. Division by p goes
// backwards.
void setup(int q) {
  dim.clear();
  tags.clear();
  nodes = {{1, U}};
  steps.clear();
  int L = M / q;
  for (int p = 2; p < q; p++)
    if (isp[p]) {
      int h = power(p, p == 2 ? L : L / 2);
      if (h == 1)
        continue;
      auto [a, b] = cap(p);
      int l = 0;
      for (I r = p; r <= h; r *= p) {
        l++;
        if (p > 7)
          tags.push_back({p, int(r), l});
      }
      if (p <= 7) {
        vector<Node> next;
        for (I r = 1; r <= h; r *= p)
          if (r > 1 || p != 2) {
            for (auto [n, w] : nodes) {
              next.push_back(
                  {n * r, up(W(w) * (r == h ? 1 : (p - 1) * (h / r / p)), h)});
            }
          }
        swap(nodes, next);
      } else
        dim.push_back({p, a, b, l, h});
    }
  map<W, int> idx;
  for (int i = 0; i < int(nodes.size()); i++)
    idx[nodes[i].n] = i;
  for (int p : {2, 3, 5, 7})
    for (int i = 0; i < int(nodes.size()); i++)
      if (nodes[i].n % (2 * p) == 0)
        steps.push_back({i, idx.at(nodes[i].n / p)});
}
using Vec = array<I, S + 1>;
// Joint distribution of tag count (last bin includes overflow) and specified
// tags.
Vec law(int x = 0, int y = 0, int z = 0) {
  Vec v{};
  v[0] = U;
  for (auto [p, a, b, l, h] : dim) {
    Vec w{};
    int least = 0;
    for (int k : {x, y, z})
      if (k && tags[k - 1].p == p)
        least = max(least, tags[k - 1].e);
    for (I j = 0, r = 1; j <= l; j++, r *= p) {
      if (j < least)
        continue;
      I m = j == 0   ? (b * p - a) * (h / p)
            : j == l ? a
                     : a * (p - 1) * (h / r / p);
      for (int s = 0; s <= S; s++)
        w[min(I(S), s + j)] += up((W)v[s] * m, b * h);
    }
    v = w;
  }
  return v;
}
int binom(int n, int k) {
  if (k == 0)
    return 1;
  if (k == 1)
    return n;
  if (k == 2)
    return n * (n - 1) / 2;
  return n * (n - 1) * (n - 2) / 6;
}
// Six times the suffix sums for a random subset of size rank. A single
// upward rounding is shared by every degree, including the negative constant.
struct Prob {
  array<array<I, 4>, S + 1> f{};
  int rank;
  Prob(Vec a, int k) : rank(k) {
    for (int s = S - 1; s >= k; s--) {
      I w = up(a[s], binom(s, k));
      for (int j = 0; j <= k; j++)
        f[s][j] = f[s + 1][j] + w * binom(s, j) * (6 / binom(k, j));
    }
  }
  W pay(I A, I B, I C = 0, I D = 0) {
    int i = rank;
    auto value = [&](int s) {
      return A * 6 + 6 * s * B / rank +
             6 * binom(s, 2) * C / max(1, binom(rank, 2)) + 6 * binom(s, 3) * D;
    };
    if (value(S - 1) <= 0)
      return 0;
    while (value(i) <= 0)
      i++;
    return W(A) * f[i][0] + W(B) * f[i][1] + W(C) * f[i][2] + W(D) * f[i][3];
  }
};
using Row = vector<int>;
int baseq, scale, cp;
constexpr int limit = 79;
// Sum over all even divisors of each small part, with large part r fixed.
Row make(I r) {
  Row t(int(nodes.size()));
  if (r > M / (2 * baseq))
    return t;
  for (int i = 0; i < int(nodes.size()); i++) {
    if (nodes[i].n > M)
      continue;
    I n = nodes[i].n;
    if (n > M / baseq / r)
      continue;
    for (I h = baseq; h <= M / (n * r); h *= baseq)
      if (isp[n * r * h + 1])
        t[i] += cp * (scale / h);
  }
  for (auto [i, j] : steps)
    t[i] += t[j];
  return t;
}
I stage(int q) {
  baseq = q;
  scale = power(q, M);
  auto [a, b] = cap(q);
  cp = a;
  I threshold = (a - b) * scale;
  Row base = make(1);
  int n = int(nodes.size()), k = int(tags.size());
  vector<W> bill(n);
  Vec f = law();
  I overflow = 0;
  for (I h = q; h <= M; h *= q)
    overflow += cp * (scale / h) * (M / h / 2);
  for (int i = 0; i < n; i++)
    bill[i] =
        W(6) * (max(0LL, base[i] - threshold) * W(f[0]) + W(overflow) * f[S]);
  int rank = q <= limit ? 3 : 2;
  vector<Row> single(k);
  vector<vector<Row>> pairs(k);
  for (int x = 0; x < k; x++) {
    single[x] = make(tags[x].h);
    Vec f = law(x + 1);
    for (int i = 0; i < n; i++)
      bill[i] += 6 * W(f[1]) * max(0LL, base[i] + single[x][i] - threshold);
    pairs[x].resize(x);
    for (int y = 0; y < x; y++)
      pairs[x][y] = make(tags[x].p == tags[y].p ? M : I(tags[x].h) * tags[y].h);
  }
  for (int x = 0; x < k; x++)
    for (int y = 0; y < x; y++) {
      Vec f = law(x + 1, y + 1);
      if (rank == 3) {
        for (int i = 0; i < n; i++)
          bill[i] += 6 * W(f[2]) *
                     max(0LL, base[i] + single[x][i] + single[y][i] +
                                  pairs[x][y][i] - threshold);
        for (int z = 0; z < y; z++) {
          Prob m(law(x + 1, y + 1, z + 1), 3);
          auto h = make(tags[x].p == tags[y].p || tags[x].p == tags[z].p ||
                                tags[y].p == tags[z].p
                            ? M
                            : I(tags[x].h) * tags[y].h * tags[z].h);
          for (int i = 0; i < n; i++)
            bill[i] += m.pay(
                base[i] - threshold, single[x][i] + single[y][i] + single[z][i],
                pairs[x][y][i] + pairs[x][z][i] + pairs[y][z][i], h[i]);
        }
      } else {
        Prob m(f, 2);
        // Drop the requirement on the smallest of three distinct primes.
        Row extra(n);
        for (int z = 0; z < y; z++) {
          if (tags[x].p == tags[y].p || tags[x].p == tags[z].p ||
              tags[y].p == tags[z].p)
            continue;
          I d = I(tags[x].h) * tags[y].h * tags[z].h;
          if (d > M / (2 * q))
            continue;
          auto h = make(d);
          for (int i = 0; i < n; i++)
            extra[i] += h[i];
        }
        for (int i = 0; i < n; i++)
          bill[i] += m.pay(base[i] - threshold, single[x][i] + single[y][i],
                           pairs[x][y][i] + extra[i]);
      }
    }
  I sum = 0;
  for (int i = 0; i < n; i++) {
    W v = (bill[i] + 6 * b * scale - 1) / (6 * b * scale);
    I pay = up(v * nodes[i].h, U);
    sum += pay;
    cost[gcd(I(nodes[i].n % 5040), 5040LL)] += pay;
  }
  return sum;
}

void screen() {
  // Largest prime factors for both the degree test and the exception list.
  vector<int> p(bound + 2);
  for (int i = 2; i <= bound + 1; i++)
    if (!p[i])
      for (int j = i; j <= bound + 1; j += i)
        p[j] = i;
  vector<int> counts(M + 1);
  for (int m = 4; m <= M; m += 2)
    if (p[m + 1] == m + 1) {
      counts[p[m]]++;
      int k = 0;
      for (int t = m; p[t] > 7;) {
        int q = p[t];
        k++;
        while (t % q == 0)
          t /= q;
      }
      if (k > 4)
        abort();
    }
  for (int q = Qmax + 1; q <= M; q++)
    if (3 * counts[q] > 2 * q)
      abort();
  for (int m = M + 2; m <= bound; m += 2)
    if (p[m + 1] == m + 1) {
      I a = 1, b = m;
      for (int t = m; p[t] > 7;) {
        int q = p[t];
        auto [x, y] = cap(q);
        a *= x;
        b *= y;
        while (t % q == 0)
          t /= q;
      }
      if (a * 500000 > b)
        printf("extra %d %lld %lld\n", gcd(m, 5040), a, b);
    }
}
int main() {
  screen();
  isp.resize(M + 2, true);
  isp[0] = isp[1] = false;
  for (int p = 2; p * p <= M + 1; p++)
    if (isp[p])
      for (int j = p * p; j <= M + 1; j += p)
        isp[j] = false;
  for (int q = 11; q <= Qmax; q++)
    if (isp[q]) {
      setup(q);
      auto v = stage(q);
      printf("stage %d %lld\n", q, v);
    }
  for (auto [b, n] : cost)
    printf("shell %d %lld\n", b, n);
}
