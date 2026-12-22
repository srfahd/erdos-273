#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <unordered_map>
#include <vector>
using namespace std;
using i64 = long long;
using w = __int128;
constexpr i64 M = 9000000000, U = 100000000000000000, C = 10000000000000;
constexpr int vMax = M / 202, qMax = M / (2 * 11 * 13 * 17);
i64 divup(w x, w y) { return x / y + (x % y != 0); }
pair<int, int> cap(int p) {
  switch (p) {
  case 11:
    return {148, 100};
  case 13:
    return {149, 100};
  case 17:
    return {152, 100};
  case 19:
    return {147, 100};
  case 23:
    return {161, 100};
  case 29:
    return {159, 100};
  case 31:
    return {157, 100};
  case 37:
    return {160, 100};
  default:
    return {20, 13};
  }
}
vector<int> primes;
vector<int> spf(vMax + 1);
vector<bool> composite(M / 3 + 3);
using arr = array<i64, 26>;
vector<arr> tails;
void sieve() {
  for (int i = 2; i <= vMax; i++) {
    if (!spf[i]) {
      primes.push_back(i);
      spf[i] = i;
      if (i <= sqrt(vMax))
        for (int z = i * i; z <= vMax; z += i)
          if (!spf[z])
            spf[z] = i;
    }
  }
  primes.resize(upper_bound(primes.begin(), primes.end(), qMax) -
                primes.begin());
  i64 stride = 3000000;
  for (i64 low = 0; low <= M + 1; low += stride) {
    i64 end = min(low + stride, M + 2);
    for (i64 p : primes) {
      if (p * p >= end)
        break;
      if (p < 5)
        continue;
      i64 b = max((low + p - 1) / p, p);
      i64 m = 6 * ((b + 5) / 6);
      for (i64 t = p * (m + 1); t < end; t += p * 6)
        composite[t / 3] = true;
      for (i64 t = p * (m + 5); t < end; t += p * 6)
        composite[t / 3] = true;
      for (; b < m; b++)
        if ((b % 6 == 1 || b % 6 == 5) && p * b < end)
          composite[p * b / 3] = true;
    }
  }
  for (int p = 5; p <= qMax; p += 2)
    if (p % 3)
      assert((p == spf[p]) == !composite[p / 3]);
  cerr << "sieve ok\n";
  arr t = {U};
  tails.resize(primes.size());
  for (int i = 4; i < primes.size(); i++) {
    tails[i] = t;
    i64 p = primes[i];
    auto [a, b] = cap(p);
    for (int r = 25; r > 0; r--) {
      i64 H = divup(w(U) * p, p - 1);
      for (int j = 1; j < r; j++)
        H = t[j] + divup(H, p);
      t[r] =
          divup(w(t[r]) * p * (b * p - a) + w(H) * a * (p - 1), w(b) * p * p);
    }
  }
}
map<int, i64> V;
map<int, int> L;
map<int, map<int, i64>> mass;
i64 omitted = U;
void smooth() {
  ifstream a("weights"), b("rows");
  assert(a && b);
  i64 g, n;
  while (a >> g >> n)
    V[g] = divup(w(n) * U, 10584000000);
  map<int, array<i64, 3>> R;
  while (b >> g >> n) {
    i64 e[2] = {}, m = 0;
    for (int z = 0; z < 6; z++) {
      i64 c;
      b >> c;
      c *= array<int, 6>{10000, 0, 8700, 9784, 9570, 8708}[z];
      e[z & 1] += c;
      m = max(m, c);
    }
    R[g] = {m, max(e[0], e[1]) - m, n * 10000};
  }
  map<i64, i64> lambda;
  vector<int> hs;
  for (i64 a = 1; 3 * a <= C; a *= 2)
    for (i64 b = a; 3 * b <= C; b *= 5)
      for (i64 c = b; 3 * c <= C; c *= 7)
        for (i64 x = c; 3 * x <= C; x *= 3) {
          omitted -= (8 * U) / (35 * x);
          auto [beta, diff, den] = R.at(gcd(x, 176400));
          lambda[3 * x] += divup(w(8) * U * beta, w(35) * x * den);
          lambda[c] += divup(w(8) * U * diff, w(35) * x * den);
          if (x <= qMax / 101)
            hs.push_back(x);
        }
  sort(hs.begin(), hs.end());
  vector<int> units;
  for (int y = 1; y < 105; y++)
    if (gcd(y, 105) == 1) {
      units.push_back(y);
      int f = 0;
      for (int h : hs) {
        f += gcd(2 * h * y + 1, 105) == 1;
        L[h] = max(L[h], f);
      }
    }
  vector<array<int, 48>> phases(105);
  for (int m = 0; m < 105; m++)
    for (int j = 0; j < 48; j++)
      phases[m][j] = gcd(2 * m * units[j] + 1, 105) == 1;
  for (auto [s, wt] : lambda) {
    if (!wt)
      continue;
    vector<i64> divisors = {1};
    for (i64 p : {2, 3, 5, 7}) {
      int l = divisors.size();
      for (i64 k = p; s % k == 0; k *= p)
        for (int j = 0; j < l; j++)
          divisors.push_back(divisors[j] * k);
    }
    int counts[48] = {};
    for (auto d : divisors) {
      auto &z = phases[d % 105];
      for (int j = 0; j < 48; j++)
        counts[j] += z[j];
    }
    int best = *max_element(counts, counts + 48);
    for (auto d : divisors)
      if (d <= qMax / 101)
        mass[d][best] += wt;
  }
  cerr << "omitted " << omitted << " hs " << hs.size() << " v " << vMax << "\n";
}
unordered_map<i64, i64> memo;
i64 activation(int h, int D, int A, int i) {
  i64 key = (((h * 1000LL + D) * 13 + A) * 200000 + i);
  auto m = memo.find(key);
  if (m != memo.end())
    return m->second;
  int lim = (7 * (primes[i] - 1)) / 20;
  w sum = w(omitted) * U;
  i64 Lh = L.at(h);
  for (auto [B, wt] : mass.at(h)) {
    int r = 0;
    for (; r < 25; r++) {
      i64 Z = i64(D) * (1 << r), t = r + A;
      i64 J = min(Z, 1 + t + t * (t - 1) / 2);
      if (Z * min<i64>(B, Lh) + J * max(0LL, B - Lh) > lim)
        break;
    }
    sum += w(wt) * tails[i][r];
  }
  return memo[key] = divup(sum, U);
}
int main() {
  smooth();
  sieve();
  vector<i64> costs;
  i64 cnt = 0, excess = 0;
  for (int v = 11 * 13 * 17; v <= vMax; v += 2) {
    if (spf[v] <= 7)
      continue;
    i64 price = divup(w(U) * 20, 13);
    int k = 0, A = 0, D = 1, P = 1;
    for (int j = v; j > 1;) {
      P = spf[j];
      k++;
      int n = 0;
      do {
        n++;
        j /= P;
      } while (spf[j] == P);
      A += n;
      D *= n + 1;
      auto [a, b] = cap(P);
      price = divup(w(price) * a, b);
    }
    if (k < 3 || 2LL * v * max(P + 1, 101) > M)
      continue;
    assert(A < 13 && D < 1000);
    int i0 =
        upper_bound(primes.begin(), primes.end(), max(97, P)) - primes.begin();
    for (auto &[h, row] : mass) {
      i64 base = 2LL * h * v;
      if (base * max(P + 1, 101) > M)
        break;
      auto ordinary = V.at(gcd(2 * h, 1058400));
      for (int i = i0; i < primes.size() && primes[i] * base <= M; i++) {
        i64 q = primes[i];
        for (i64 m = base * q; m <= M; m *= q) {
          if ((m + 1) % 3 == 0 || composite[(m + 1) / 3])
            continue;
          cnt++;
          i64 val =
              divup(w(price) * min(ordinary, 2 * h * activation(h, D, A, i)),
                    w(U) * m);
          if (val > 145000000) {
            excess += val - 145000000;
            costs.push_back(val);
          }
        }
      }
    }
  }
  cerr << "candidates " << cnt << " above " << costs.size() << " excess "
       << excess << " cache " << memo.size() << "\n";
  sort(costs.rbegin(), costs.rend());
  assert(cnt == 26102458 && costs.size() == 1336346 &&
         excess == 523121280833100);
  i64 z = accumulate(costs.begin(), costs.begin() + 1292213, 0LL);
  assert(z == 710395033374227);
  cerr << "sum " << z << " first excluded " << costs[1292213] << " plus "
       << z + costs[1292213] << "\n";
}
