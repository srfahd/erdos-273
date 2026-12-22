// Scalar upper certificate for pair cofactors. See high.md.
// Build with -O3 -std=c++17 -ftrapv and assertions enabled.
#include <algorithm>
#include <array>
#include <cassert>
#include <climits>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <numeric>
#include <vector>
#ifdef NDEBUG
#error Keep assertions enabled
#endif
static_assert(ULLONG_MAX == 18446744073709551615ULL);
using namespace std;
using I = long long;
using W = __int128;
using U = unsigned long long;
constexpr I L = 40, S = 10000000000000000LL, N = 4194304, H = 100000000000000LL,
            H1 = 1000000000, M = 3000;
using law = array<I, L>;
using matrix = array<law, 7>;
int group(I p) { return (p % 11 == 0) + 2 * (p % 13 == 0) + 4 * (p % 17 == 0); }
I up(W a, W b = S) {
  assert(a >= 0 && b > 0 &&
         a + b - 1 <= W(LLONG_MAX) * min(b, W(1000000000000000000LL)));
  return (a + b - 1) / b;
}
I mul(I a, I b) { return up(W(a) * b); }
I D(I r) { return (r * r + r) / 2 + 1; }
vector<int> primes;
vector<I> xs, wt;
vector<pair<int, int>> steps;
int n;
I omitted = S * 35 / 16;
// Upper functions F_g at integer thresholds.
struct Phase {
  array<I, M + 1> f{};
  void add(const vector<int> &b, int l, int h) {
    array<I, M + 1> mass{};
    for (int i = l; i < h; i++)
      mass[b[i]] += wt[i];
    I a = 0, c = 0;
    for (int j = M; j >= 0; j--) {
      f[j] = max(f[j], c);
      a += mass[j];
      c += a;
    }
  }
  I at(I a, I b) const { // f(a/b) by linear interpolation
    if (a >= M * b)
      return 0;
    return up(W(f[a / b]) * (b - a % b) + W(f[a / b + 1]) * (a % b), b);
  }
  law costs(I q, const law &R) const {
    law t{}, u{};
    for (int r = 0; r < L; r++) {
      t[r] = up(W(20) * at(7 * (q - 1), 20 * D(r)), 13 * (q - 1));
    }
    for (int k = 0; k < L; k++) {
      W x = 0;
      for (int r = 0; r + k < L; r++)
        x += W(R[r]) * t[r + k];
      u[k] = up(x);
    }
    return u;
  }
} full[7], high[7];
void init() {
  vector<bool> ok(N + 1, true);
  for (int p = 2; p <= N; p++)
    if (ok[p]) {
      primes.push_back(p);
      if (p <= N / p)
        for (int j = p * p; j <= N; j += p)
          ok[j] = false;
    }
  xs = {2};
  for (int p : {2, 3, 5, 7}) {
    int h = xs.size();
    for (int i = 0; i < h; i++)
      for (I x = xs[i]; x <= H / p;)
        xs.push_back(x *= p);
  }
  sort(xs.begin(), xs.end());
  n = upper_bound(xs.begin(), xs.end(), H1) - xs.begin();
  vector<pair<int, int>> all;
  for (int p : {2, 3, 5, 7}) {
    for (int i = 0; i < int(xs.size()); i++)
      if (xs[i] % (2 * p) == 0) {
        int j = lower_bound(xs.begin(), xs.end(), xs[i] / p) - xs.begin();
        assert(j < i && xs[j] * p == xs[i]);
        all.emplace_back(i, j);
        if (i < n)
          steps.emplace_back(i, j);
      }
  }
  vector<int> b(xs.size(), 1);
  for (auto [i, j] : all)
    b[i] += b[j];
  for (int i = 0; i < int(xs.size()); i++) {
    assert(b[i] < M);
    wt.push_back(up(S * 8, 35 * xs[i]));
    omitted -= (S * 8 / (35 * xs[i])) * b[i];
  }
  assert(omitted >= 0 && n == 4604 && xs.size() == 23864);
  printf("Smooth states %d of %zu, omitted first moment <= %lld / %lld\n", n,
         xs.size(), omitted, S);
  // Loop over the phase modulo W0 and use 17 parallel columns for the final
  // prime.
  constexpr int W0 = 15015;
  vector<char> okr(W0);
  for (int i = 0; i < W0; i++)
    okr[i] = (gcd(1 + i, W0) == 1);
  vector<int> residue;
  vector<array<unsigned short, 17>> mask(xs.size()), buf(xs.size());
  for (int i = 0; i < int(xs.size()); i++) {
    residue.push_back(xs[i] % W0);
    for (int u = 0; u < 17; u++)
      mask[i][u] = ((1 + xs[i] * u) % 17 != 0);
  }
  for (int r = 1; r < W0; r++)
    if (gcd(r, 105) == 1) {
      for (int i = 0; i < int(xs.size()); i++)
        buf[i] =
            okr[r * residue[i] % W0] ? mask[i] : array<unsigned short, 17>{};
      for (auto [i, j] : all)
        for (int u = 0; u < 17; u++)
          buf[i][u] += buf[j][u];
      for (int u = 0; u < 17; u++) {
        int g = (r % 11 == 0) + 2 * (r % 13 == 0) + 4 * (u == 0);
        if (g == 7)
          continue;
        for (int i = 0; i < int(xs.size()); i++)
          b[i] = buf[i][u];
        full[g].add(b, 0, b.size());
        high[g].add(b, n, b.size());
      }
    }
  for (int g = 0; g < 7; g++)
    assert(full[g].f[0] > 0 && high[g].f[0] > 0);
}
// For each possible w mod p mark those b=xs[i] with 1+bw nonzero mod p.
struct Sieve {
  vector<U> blocks;
  int p, l;
  Sieve(int P) : p(P), l((n + 63) / 64) {
    blocks.assign(p * l, ~U(0));
    vector<int> inv(p, 0);
    inv[1] = p - 1;
    for (int i = 2; i < p; i++)
      inv[i] = (p - I(p / i) * inv[p % i] % p) % p;
    for (int i = 1; i < p; i++)
      assert((1 + I(i) * inv[i]) % p == 0);
    for (int i = 0; i < n; i++)
      if (xs[i] % p)
        blocks[inv[xs[i] % p] * l + i / 64] ^= U(1) << (i % 64);
  }
};
vector<Sieve> sieve;
vector<U> bits;
vector<unsigned short> countbuf;
using Table = array<I, M + 1>;
Table table(I q, const law &R, int k) {
  Table t{};
  for (int j = 0; j <= M; j++) {
    W v = 0;
    for (int r = 0; r + k < L; r++) {
      I d = D(r + k);
      I m = 20 * j * d - 7 * (q - 1);
      if (m > 0)
        v += up(W(m) * R[r], 13 * (q - 1) * d);
    }
    assert(v <= LLONG_MAX);
    t[j] = v;
  }
  return t;
}
// Necessary Fermat condition using Montgomery residues modulo n.
// All arithmetic in U intentionally reduces modulo 2^64.
bool fermat(U n) {
  assert(n > 2 && n < (U(1) << 62) && n % 2 == 1);
  U inv = 1;
  for (int i = 0; i < 6; i++)
    inv *= 2 - n * inv;
  assert(n * inv == 1);
  U unit = (-n) % n, y = unit;
  for (int i = 63 - __builtin_clzll(n - 1); i >= 0; i--) {
    W a = W(y) * y;
    U l = U(a) * (-inv);
    W z = a + W(l) * n;
    assert(U(z) == 0);
    y = z >> 64;
    if (y >= n)
      y -= n;
    if (((n - 1) >> i) & 1) {
      y *= 2;
      if (y >= n)
        y -= n;
    }
  }
  return y == unit;
}
I label(I q, I w, const Table &t) {
  fill(bits.begin(), bits.end(), ~U(0));
  for (auto &s : sieve) {
    if (2 * w + 1 <= s.p || (q > 1500 && s.p > 499))
      break;
    const U *a = &s.blocks[(w % s.p) * s.l];
    for (int j = 0; j < s.l; j++)
      bits[j] &= a[j];
  }
  for (int i = 0; i < n; i++)
    countbuf[i] = (bits[i / 64] >> (i % 64)) & 1;
  if (w <= q * 10000) {
    for (int i = 0; i < n; i++)
      if (countbuf[i])
        countbuf[i] = fermat(1 + xs[i] * w);
  }
  for (auto [i, j] : steps)
    countbuf[i] += countbuf[j];
  W x = 0;
  for (int i = 0; i < n; i++)
    x += W(t[countbuf[i]]) * wt[i];
  return up(x);
}
// Each tag is a single prime power v=p^k, with upper and lower masses.
struct Tag {
  I v, p, hi, lo;
  int k;
};
struct State {
  law R{}; // Probability bounds for Omega(Y)<L.
  matrix single{},
      A{}; // Single prime powers, and all pair cofactors including 1.
  I E3 = S, single_mass = 0;
  vector<Tag> tags;
  State() { R[0] = A[0][0] = S; }
  void update(I p) {
    I a = 20, b = 13;
    if (p <= 37) {
      a = p == 11   ? 148
          : p == 13 ? 149
          : p == 17 ? 152
          : p == 19 ? 147
          : p == 23 ? 161
          : p == 29 ? 159
          : p == 31 ? 157
                    : 160;
      b = 100;
    }
    single_mass += up(a * S, b * (p - 1));
    I h = 0, hi = up(a * S, b * p), lo = (a * S) / (b * p), v = p;
    law s{};
    int g = group(p);
    for (int j = 0; j < L; j++) {
      I prev = R[j];
      R[j] = up(W(prev) * (b * p - a) * p + W(a) * (p - 1) * h, b * p * p);
      h = prev + up(h, p);
      if (j == 0)
        continue;
      s[j] = hi;
      A[g][j] += hi;
      for (int t = 0; t <= 4; t++)
        for (int i = 1; i + j < L; i++)
          if (single[t][i])
            A[g | t][j + i] += mul(hi, single[t][i]);
      if (v <= 20000)
        tags.push_back({v, p, hi, lo, j});
      if (v <= N)
        v *= p;
      hi = up(hi, p);
      lo /= p;
    }
    E3 += up(W(E3) * 2 * a, b * (p - 3));
    for (int j = 0; j < L; j++)
      single[g][j] += s[j];
  }
};
int main(int argc, char **argv) {
  // Optional lower cutoff for a shorter verification of the upper range.
  const I low = argc == 1 ? 97 : atoll(argv[1]);
  assert(low >= 97 && low <= 997);
  init();
  constexpr int stop = 4000, B = 997, maxv = 20000, K = 5;
  for (int p : primes)
    if (p > 2 && p <= B)
      sieve.emplace_back(p);
  countbuf.resize(n);
  bits.resize((n + 63) / 64);
  State s;
  vector<I> cuts = {97,   113,  127,  149,   173,    199,     223,  250,
                    251,  397,  500,  700,   701,    997,     1500, 2000,
                    3000, 4000, 5000, 10000, 100000, 1000000, N};
  vector<I> totals(cuts.size(), 0);
  I calls = 0;

  for (I q : primes)
    if (q >= 11) {
      if (q > low) {
        // Generic phase bound for every v and every e.
        matrix G;
        for (int g = 0; g < 7; g++)
          G[g] = full[g].costs(q, s.R);
        W plain = 0;
        for (int g = 0; g < 7; g++)
          for (int k = 0; k < L; k++)
            plain += W(G[g][k]) * s.A[g][k];
        I base = up(plain);
        I cost = base;
        I selected = 0, rest = 0;
        if (q <= stop) {
          // Refine selected v for e=1 and x<=H1.
          matrix J;
          for (int g = 0; g < 7; g++)
            J[g] = high[g].costs(q, s.R);
          matrix used{};
          W x = 0;
          auto pay = [&](I v, I hi, I lo, int k, const Table &t) {
            calls++;
            int g = group(v);
            x += W(hi) * (label(q, q * v, t) + J[g][k]);
            used[g][k] += lo;
          };

          vector<Table> ts;
          for (int k = 0; k <= K; k++)
            ts.push_back(table(q, s.R, k));
          pay(1, S, S, 0, ts[0]);
          int nt = s.tags.size();
          for (int i = 0; i < nt; i++) {
            auto a = s.tags[i];
            if (a.k > K || (a.k > 1 && a.v > maxv))
              continue;
            pay(a.v, a.hi, a.lo, a.k, ts[a.k]);
            for (int j = 0; j < i; j++) {
              auto b = s.tags[j];
              if (b.p == a.p || b.k + a.k > K || (b.k > 1 && b.v > maxv))
                continue;
              if (q > 1000 && b.p > 200)
                continue;
              if (q > 2000 && b.p > 71)
                continue;
              if (q > 3000 && b.p > 29)
                continue;
              pay(a.v * b.v, mul(a.hi, b.hi), W(a.lo) * b.lo / S, a.k + b.k,
                  ts[a.k + b.k]);
            }
          }
          selected = up(x);
          W y = 0;
          for (int g = 0; g < 7; g++)
            for (int k = 0; k < L; k++) {
              assert(s.A[g][k] >= used[g][k]);
              y += W(G[g][k]) * (s.A[g][k] - used[g][k]);
            }
          rest = up(y);
          cost = up(W(q - 1) * (selected + rest) + base, q);
        }
        // Excluded ranges R+k>=L and X>H.
        assert(s.E3 <= 400 * S && L == 40);
        I over = up(W(20) * 35 * s.E3 * 8000,
                    W(13) * 16 * (q - 1) * 12157665459056928801ULL);
        I mass =
            S + s.single_mass + up(W(s.single_mass) * s.single_mass, 2 * S);
        I lost = up(W(20) * omitted * mass, W(S) * 13 * (q - 1));
        cost += over + lost;
        for (int j = 0; j < int(cuts.size()); j++)
          if (q > cuts[j])
            totals[j] += cost;
      }
      s.update(q);
    }
  I tail = up(W(s.E3) * 17 * 1000, W(2) * N * N);
  printf("Labels %lld, upper E3 %lld / %lld\n", calls, s.E3, S);
  printf("Q, upper numerator for q>Q with denominator %lld\n", S);
  for (int j = 0; j < int(cuts.size()); j++)
    if (cuts[j] >= low) {
      I val = totals[j] + tail;
      printf("%lld %lld\n", cuts[j], val);
      if (cuts[j] == 997)
        assert(val <= 3567112313045LL);
    }
}
