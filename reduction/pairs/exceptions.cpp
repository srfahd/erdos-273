// Enumerate all m <= LIMIT with >=4 distinct prime divisors above 7,
// largest >=101. Input is the table of maximum surviving weights.
#include <algorithm>
#include <cassert>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
using I = long long;
using W = __int128;
constexpr I U = 10000000000000000LL, B = 1058400;
#ifndef LIMIT
#define LIMIT 2000000000
#endif
vector<bool> prime(LIMIT + 2, true);
vector<int> ps;
vector<I> prices(B + 1);
I up(W x, W y) {
  assert(x >= 0 && y > 0 && x <= W(9000000000000000000LL) * y);
  return (x + y - 1) / y;
}
const int small[] = {148, 149, 152, 147, 161, 159, 157, 160};
vector<pair<int, I>> hits;
void walk(I m, int i, int k, I price) {
  if (k >= 4 && ps[i - 1] >= 101 && prime[m + 1])
    hits.emplace_back(ps[i - 1], up(price, m));
  for (int j = i; j < ps.size(); j++) {
    I p = ps[j], t = m * p;
    if (t > LIMIT)
      break;
    W check = t;
    for (int r = k + 1; r < 4; r++)
      check *= p;
    if (check > LIMIT)
      break;
    I next = j < 8 ? up(W(price) * small[j], 100) : up(W(price) * 20, 13);
    for (; t <= LIMIT; t *= p)
      walk(t, j + 1, k + 1, next);
  }
}
void smooth(I n, int i) {
  if (i == 4) {
    I a = prices[gcd(n, B)];
    assert(a > 0);
    walk(n, 0, 0, a);
    return;
  }
  constexpr int p[] = {2, 3, 5, 7};
  for (; n * 11 * 13 * 17 * 101 <= LIMIT; n *= p[i])
    smooth(n, i + 1);
}

int main() {
  I g, v;
  while (cin >> g >> v)
    prices.at(g) = up(W(v) * U, B * 10000);
  for (I i = 2; i * i <= LIMIT + 1; i++)
    if (prime[i])
      for (I j = i * i; j <= LIMIT + 1; j += i)
        prime[j] = false;
  for (int p = 11; W(p) * 2 * 11 * 13 * 17 <= LIMIT; p++)
    if (prime[p])
      ps.push_back(p);
  assert(ps.size() >= 8 && ps[7] == 37);
  smooth(2, 0);
  sort(hits.begin(), hits.end(),
       [](auto a, auto b) { return a.second > b.second; });
  for (auto [p, w] : hits)
    cout << p << " " << w << "\n";
}
