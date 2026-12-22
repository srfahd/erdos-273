#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <fstream>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
using I = int64_t;
using W = __int128;
const I scale = 10000000000000000LL, B = 1058400;
I u(W x, W y) { return (x + y - 1) / y; }
int main() {
  vector<int> ps;
  vector<bool> ok(412000, true);
  for (int i = 2; i < ok.size(); i++)
    if (ok[i]) {
      ps.push_back(i);
      if (i < 1000)
        for (int j = i * i; j < ok.size(); j += i)
          ok[j] = false;
    }
  vector<I> weights(B + 1, 0);
  I g, x;
  while (cin >> g >> x)
    weights[g] = u(W(x) * scale, 10000 * B);
  vector<pair<I, I>> fees;
  const I lim = 1000000000, block = 2000000;
  vector<unsigned char> k(block);
  vector<int> q(block);
  vector<unsigned char> good(block);
  for (I start = 1; start <= lim; start += block) {
    I top = min(start + block, lim + 1);
    fill(k.begin(), k.end(), 0);
    fill(q.begin(), q.end(), 0);
    fill(good.begin(), good.end(), 1);
    for (int p : ps) {
      if (p != 2 && I(p) * p < 2 * top) {
        I h = (p - 1) / 2;
        for (I j = max((I(p) * p - 1) / 2, h + p * ((start - h + p - 1) / p));
             j < top; j += p)
          good[j - start] = 0;
      }
      if (p < 11)
        continue;
      for (I j = p * ((start + p - 1) / p); j < top; j += p) {
        k[j - start]++;
        q[j - start] = p;
      }
    }
    for (I j = start; j < top; j++) {
      if (!good[j - start] || k[j - start] < 4 || q[j - start] < 101)
        continue;
      I m = 2 * j;
      I w = weights[gcd(m, B)];
      assert(w > 0);
      int r = k[j - start];
      int small[] = {148, 149, 152, 147, 161, 159, 157, 160};
      for (int i = 0; i < 8; i++)
        if (m % ps[i + 4] == 0) {
          w = u(W(w) * small[i], 100);
          --r;
        }
      while (r--)
        w = u(W(w) * 20, 13);
      fees.emplace_back(u(w, m), q[j - start]);
    }
  }
  sort(fees.rbegin(), fees.rend());
  for (auto [w, p] : fees)
    printf("%lld %lld\n", (long long)p, (long long)w);
}
