// Directed coefficients for the unrestricted middle-range functional.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
using Z = __int128;
using I = long long;
using U = uint64_t;
using V = __uint128_t;
constexpr I R = 529200, W = 255255, M = 1000000000000000000LL;
vector<int> ps;
I N, N2;
int Q, j, q;
int num(int i) {
  constexpr int t[] = {100, 100, 100, 100, 148, 149,
                       152, 147, 161, 159, 157, 160};
  return i < 12 ? t[i] : 20;
}
int den(int i) { return i < 12 ? 100 : 13; }
I narrow(Z a) {
  assert(0 <= a && a <= (Z(1) << 63) - 1);
  return I(a);
}
Z up(Z a, Z b) {
  assert(a >= 0 && b > 0);
  return (a + b - 1) / b;
}
constexpr int G = 180;
int ip[R + 1], step[G][4];
I gs[G];
Z moment;
vector<I> wheel(W);
bool cop[W];
int shell(I n) { return ip[gcd(n, R)]; }
void setup() {
  for (int p = 2; p <= Q; p++) {
    bool prime = true;
    for (int u : ps)
      if (p % u == 0) {
        prime = false;
        break;
      }
    if (prime)
      ps.push_back(p);
  }
  for (int r = 0; r < W; r++)
    cop[r] = gcd(I(r), W) == 1;
  int k = 0;
  for (int n = 1; n <= R; n++)
    if (R % n == 0) {
      ip[n] = k;
      gs[k++] = n;
    }
  assert(k == G && gs[0] == 1);
  for (int k = 0; k < G; k++)
    for (int i = 0; i < 4; i++)
      step[k][i] = shell(gs[k] * ps[i]);
  moment = M;
  wheel[1] = M;
}
// F(y) = sum_x wheel[x] [gcd(1+2xy,W)>1]. Apply each coprimality
// test along one CRT dimension, then subtract from the unsieved sum.
vector<I> phase;
void transform() {
  phase = wheel;
  I total = accumulate(wheel.begin(), wheel.end(), 0LL);
  for (int p : {3, 5, 7, 11, 13, 17}) {
    int inv[17]{};
    for (int u = 1; u < p; u++)
      for (int v = 1; v < p; v++)
        if ((1 + 2 * u * v) % p == 0)
          inv[u] = v;
    for (int b = 0; b < W / p; b++) {
      I t[17]{}, sum = 0;
      for (int r = b; r < W; r += W / p) {
        t[r % p] = phase[r];
        sum += phase[r];
      }
      for (int r = b; r < W; r += W / p)
        phase[r] = sum - (r % p ? t[inv[r % p]] : 0);
    }
  }
  for (auto &t : phase) {
    assert(t <= total);
    t = total - t;
  }
}
Z residue1[G], residue2[G];
void small(int i, int g, I m, int r) {
  if (i == 4) {
    residue1[g] += Z(m) * phase[I(r) * q % W] / M;
    residue2[g] += Z(m) * phase[I(r) * q * q % W] / M;
    return;
  }
  int p = ps[i];
  for (; m; m /= p, r = r * p % W, g = step[g][i])
    small(i + 1, g, m, r);
}
void advance(int i) {
  int p = ps[i], a = num(i), b = den(i);
  moment = up(moment * (b * (p - 1) + a), b * (p - 1));
  vector<I> t = wheel;
  for (int r = 0; r < W; r++)
    if (wheel[r] > 0) {
      I h = narrow(Z(wheel[r]) * a / (b * p));
      for (I x = r * p % W; h; h /= p, x = x * p % W)
        t[x] += h;
    }
  wheel.swap(t);
}
// Input has already passed the tests through 17.
bool possible(U m) {
  if (m % 19 == 0 || m % 23 == 0 || m % 29 == 0 || m % 31 == 0 || m % 37 == 0 ||
      m % 41 == 0 || m % 43 == 0 || m % 47 == 0 || m % 53 == 0 || m % 59 == 0 ||
      m % 61 == 0 || m % 67 == 0 || m % 71 == 0 || m % 73 == 0 || m % 79 == 0 ||
      m % 83 == 0 || m % 89 == 0 || m % 97 == 0)
    return false;
  assert((m & 1) && m > 97 && m < (U(1) << 58));
  U inv = 1;
  for (int h = 0; h < 6; h++)
    inv *= 2 - m * inv;
  U one = (U(0) - m) % m, x = one;
  for (U mask = U(1) << (63 - __builtin_clzll(m - 1)); mask; mask >>= 1) {
    V square = V(x) * x;
    U k = (-inv) * U(square);
    x = (square + V(k) * m) >> 64;
    if (x >= m)
      x -= m;
    if ((m - 1) & mask) {
      x += x;
      if (x >= m)
        x -= m;
    }
  }
  return x == one;
}
// First-crossing tree and divisor transform adapted from dozen/cross.cpp.
struct node {
  int end, x;
};
vector<node> data1;
Z rejected1[G], rejected2[G], cred[G];
I leaves;
inline int keep(I n, I m, int g, Z *rejected) {
  if (!cop[n % W])
    return 0;
  if (possible(n))
    return 1;
  rejected[g] += m;
  return 0;
}
// h/M is a lower bound for P(n|T). g indexes gcd(n,R).
void build(I n, int i, I h, int g) {
  int id = data1.size();
  int a = keep(2 * n * q + 1, h, g, rejected1);
  int b = n > N2 ? cop[(2 * (n % W) * q * q + 1) % W]
                 : keep(2 * n * q * q + 1, h, g, rejected2);
  data1.push_back({0, q * a + b});
  if (n <= N) {
    for (int k = i; k < j; k++) {
      I hh = k == i && n > 1 ? h / ps[k]
                             : narrow(Z(h) * num(k) / (den(k) * ps[k]));
      build(n * ps[k], k, hh, k < 4 ? step[g][k] : g);
    }
  } else
    leaves++;
  assert(data1.size() < INT32_MAX);
  data1[id].end = data1.size();
}
void merge_at(int src, int dst) {
  data1[dst].x += data1[src].x;
  for (int x = src + 1, y = dst + 1; y < data1[dst].end;
       x = data1[x].end, y = data1[y].end) {
    assert(x < data1[src].end);
    merge_at(x, y);
  }
}
void accumulate(int id) {
  for (int hi = id + 1; hi < data1[id].end; hi = data1[hi].end) {
    data1[hi].x += data1[id].x;
    int pos = hi + 1;
    if (pos < data1[hi].end)
      for (int x = data1[hi].end, y = data1[pos].end; y < data1[hi].end;
           x = data1[x].end, y = data1[y].end) {
        assert(x < data1[id].end);
        merge_at(x, y);
      }
    accumulate(hi);
  }
}
int idx;
Z mass = 0;
// m/M bounds below the probability of the ordered prefix n.
void scan(I n, int i, I m, int g) {
  const int count = data1[idx++].x;
  const int cap = 7 * q * q, base = min(20 * count, cap);
  int k = i;
  while (k < j && n * ps[k] <= N) {
    int a = k == i && n > 1 ? den(k) : num(k), b = den(k) * ps[k];
    scan(n * ps[k], k, narrow(Z(m) * a / b), k < 4 ? step[g][k] : g);
    m = narrow(Z(m) * (b - a) / b);
    k++;
  }
  // With additional primes through 7 the price could change. Skip those
  // branches, retaining the conditional mass for no such extension.
  I left;
  for (; k < j && k < 4; k++) {
    int a = den(k), b = den(k) * ps[k];
    I t = m / ps[k];
    mass += t;
    m = narrow(Z(m) * (b - a) / b);
    idx++;
  }
  mass += m;
  // Every remaining child is a leaf. Their individual increments have
  // disjoint supports in the list of divisors, even when i=k.
  left = m;
  if (base < cap)
    for (; k < j; k++) {
      int a = k == i ? den(k) : num(k), b = den(k) * ps[k];
      int gain = min(cap - base, 20 * (data1[idx++].x - count));
      assert(gain >= 0);
      left -= narrow(Z(left) * a * gain / (I(b) * (cap - base)));
    }
  else
    idx += j - k;
  cred[g] += Z(m) * cap - Z(left) * (cap - base);
}
void evaluate() {
  data1.clear();
  fill_n(cred, G, 0);
  fill_n(rejected1, G, 0);
  fill_n(rejected2, G, 0);
  idx = 0;
  leaves = 0;
  mass = 0;
  build(1, 0, M, 0);
  accumulate(0);
  scan(1, 0, M, 0);
  assert(idx == data1.size());
  assert(0 <= M - mass && M - mass <= Z(idx) * 1000);
  transform();
  fill_n(residue1, G, 0);
  fill_n(residue2, G, 0);
  small(0, 0, M, 1);
  cout << q << " " << idx << " " << leaves << " " << narrow(M - mass);
  for (int g = 0; g < G; g++) {
    I a = 1, b = gs[g];
    for (int p : {2, 3, 5, 7})
      if ((R / gs[g]) % p)
        a *= p, b *= p - 1;
    Z raw = up(moment * a, b);
    Z x = raw - residue1[g] - rejected1[g];
    Z y = raw - residue2[g] - rejected2[g];
    assert(x >= 0 && y >= 0 && cred[g] >= 0);
    Z cost = up(20 * ((x * q + y) * (q - 1) + raw), 13LL * q * q * (q - 1));
    Z rebate = cred[g] / (13 * q * q);
    cout << " " << narrow(cost) << " " << narrow(rebate);
  }
  cout << endl;
}
int main(int argc, char **argv) {
  assert(argc == 5);
  int start = atoi(argv[1]);
  Q = atoi(argv[2]);
  N = atoll(argv[3]);
  N2 = atoll(argv[4]);
  assert(101 <= start && start <= Q && Q <= 1000 && 0 < N &&
         N <= 100000000000LL && 0 <= N2 && N2 <= N);
  if (N == 1000000000 && Q <= 211)
    data1.reserve(170000000);
  setup();
  for (j = 4; j < ps.size(); j++) {
    q = ps[j];
    if (q >= start)
      evaluate();
    advance(j);
  }
}
