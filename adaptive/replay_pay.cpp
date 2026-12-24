#include <algorithm>
#include <cassert>
#include <climits>
#include <cstdio>
#include <iostream>
#include <map>
#include <numeric>
#include <vector>
using namespace std;
using Z = __int128;
using I = long long;
constexpr Z U = 1000000000000000000LL, M = U * 1000000;
constexpr int ps[] = {2,  3,  5,  7,   11,  13,  17,  19,  23, 29, 31,
                      37, 41, 43, 47,  53,  59,  61,  67,  71, 73, 79,
                      83, 89, 97, 101, 103, 107, 109, 113, 127, 131};
constexpr int a[] = {100, 100, 100, 100, 157, 162, 170, 174, 191, 193,
                     194, 212, 214, 234, 244, 268, 251, 260, 268, 268,
                     268, 268, 268, 268, 268, 268, 268, 268, 268, 268, 268, 268};
constexpr int b[] = {100, 100, 100, 100, 158, 164, 157, 152, 166, 193,
                     194, 228, 246, 257, 260, 265, 200, 203, 240, 240,
                     240, 240, 240, 240, 240, 240, 240, 240, 240, 240, 240, 240};
constexpr I N = 400000000000LL / 6;
struct Cell {
  Z prob;
  I t;
  int A, B;
};
vector<Cell> v;
int step;
void rec(int i, I t, Z mass) {
  if (i < 0) {
    v.push_back({mass, t, 0, 0});
    return;
  }
  I p = ps[i];
  rec(i - 1, t, mass * (100 * p - a[i]) / (100 * p));
  if (t * p > N)
    return;
  rec(i - 1, t * p, mass * a[i] * (100 * p - b[i]) / (10000 * p * p));
  for (I r = p * p; r <= N / t; r *= p)
    rec(i - 1, t * r, (mass * a[i] * b[i] / (10000 * r)) * (p - 1) / p);
}
bool possible(I n) {
  for (int p : ps)
    if (p <= 127 && n % p == 0)
      return n == p;
  I h = n - 1;
  Z u = 1, z = 2;
  while (h) {
    if (h % 2)
      u = (u * z) % n;
    z = (z * z) % n;
    h /= 2;
  }
  return u == 1;
}
int main() {
  int q, aq, bq;
  I f, L, G, J;
  cin >> q >> aq >> bq >> f >> L >> G >> J;
  for (step = 0; ps[step] != q; step++) {
  }
  int D = 100 * q;
  assert(step <= 31);
  assert(a[step] == aq && b[step] == bq);
  map<tuple<int, int, int>, Z> expected, seen;
  for (int k = 0; k < J; k++) {
    int d, i, n;
    cin >> d >> i >> n;
    while (n--) {
      int g;
      I v;
      cin >> g >> v;
      expected[{d, i, g}] = Z(v) * 1000000 * D;
    }
  }
  assert(cin);
  rec(step - 1, 1, M);
  sort(v.begin(), v.end(), [](auto &x, auto &y) { return x.t < y.t; });
  vector<int> la, lb;
  for (auto &c : v) {
    c.A = c.t % 3 != 0 && possible(2 * q * c.t + 1);
    c.B = possible(6 * q * c.t + 1);
    if (c.t <= 50) {
      if (c.A)
        la.push_back(c.t);
      if (c.B)
        lb.push_back(c.t);
    }
  }
  for (int j = step - 1; j >= 0; j--) {
    int p = ps[j], k = 0;
    for (auto &c : v)
      if (c.t % p == 0) {
        I t = c.t / p;
        while (v[k].t < t)
          k++;
        assert(v[k].t == t);
        c.A += v[k].A;
        c.B += v[k].B;
      }
  }
  Z credit = 0;
  for (auto &c : v) {
    int u = max(0, aq * c.A - (aq - 100) * q);
    int h = max(0, aq * (c.A + c.B) - (aq - 100) * q) - u;
    assert(h >= 0 && h <= aq * c.B && u <= aq * c.A);
    if (u + h == 0)
      continue;
    int g = gcd(c.t, 840LL);
    credit += c.prob * (3 * u + h);
    auto account = [&](int d, int due, const vector<int> &lbl) {
      for (int i : lbl) {
        if (!due)
          break;
        if (c.t % i == 0) {
          seen[{d, i, g}] += (c.prob + 2 * step) * min(due, aq);
          due = max(0, due - aq);
        }
      }
      if (due)
        seen[{d, -g, g}] += (c.prob + 2 * step) * due;
    };
    account(2, u, la);
    account(6, h, lb);
  }
  assert(expected.size() == seen.size());
  I slack = credit / (6 * D * 1000000LL) - G;
  assert(slack >= 0);
  I worst = LLONG_MAX;
  for (auto &[k, bound] : seen) {
    Z diff = expected.at(k) - bound;
    assert(diff >= 0);
    worst = min(worst, I(diff / (1000000LL * D)));
  }
  cout << q << " " << v.size() << " " << slack << " " << worst << " "
       << seen.size() << endl;
}
