// Enumerate the cofactor periods with projection mass above 1 / B.
#include <algorithm>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <unordered_map>
#include <vector>

using I = long long;
constexpr I scale = 10000;
#ifdef PACKING
constexpr I B = 2700000;
I bound[13];
int needed(I cost) {
  // Minimum count required by the column bound.
  int j = 0;
  while (j <= 12 &&
         __int128(cost) * 1000000000000LL < __int128(B) * scale * bound[j])
    ++j;
  assert(j <= 12);
  if (j <= 2)
    return 10 * j;
  int r = 1;
  while (r < 10 &&
         __int128(cost) * 10000000000000LL <
             __int128(B) * scale * ((10 - r) * bound[j - 1] + r * bound[j]))
    ++r;
  return 10 * (j - 1) + r;
}
#else
constexpr I B = 7000000;
int needed(I) { return 0; }
#endif
constexpr int limit = 12000000;
struct Factor {
  I p, a, b, c, d;
};
struct Period {
  I cost, D;
  int tau, largest;
  std::vector<int> column;
};

std::vector<int> primes;
std::vector<Factor> factors;
std::vector<Period> periods;

void visit(int i, I cost, I D, int tau) {
  int upper = tau;
#ifdef PACKING
  upper += needed(cost) - 1;
#endif
  if (i && upper >= 106 && factors[i - 1].p < 5 * upper)
    periods.push_back({cost, D, tau, int(factors[i - 1].p), {}});
  for (int j = i; j < int(factors.size()); ++j) {
    auto [p, a, b, c, d] = factors[j];
    if (p > 700 && cost * p > 2 * B * scale)
      break;
    I t = cost, n = D;
    for (int e = 1;; ++e) {
      // Lower bound for scale / rho, rounded down at each digit.
      t = e == 1 ? t * p * b / a : e == 2 ? t * p * d / c : t * p;
      if (t > B * scale)
        break;
      n *= p;
      visit(j + 1, t, n, tau * (e + int(p != 2)));
    }
    if (i == 0)
      break; // The period is even.
  }
}

bool test(I n, bool quick) {
  for (I p : primes) {
    if ((quick && p > 127) || p * p > n)
      return true;
    if (n % p == 0)
      return false;
  }
  std::abort();
}

int main() {
  std::vector<bool> composite(limit + 1);
  for (int p = 2; p <= limit; ++p)
    if (!composite[p]) {
      primes.push_back(p);
      for (int i = p + p; i <= limit; i += p)
        composite[i] = true;
      if (p < 3000) {
        I r, a, b, c, d;
        int count = std::scanf("%lld%lld%lld%lld%lld", &r, &a, &b, &c, &d);
        assert(count == 5 && p == r);
        factors.push_back({p, a, b, c, d});
      }
    }

#ifdef PACKING
  for (auto &v : bound) {
    int count = std::scanf("%lld", &v);
    assert(count == 1);
  }
#endif
  visit(0, scale, 1, 1);
  std::vector<I> divisors;
  std::unordered_map<I, int> index;
  int top = 0;
  for (auto &row : periods) {
    top = std::max(top, row.tau);
    assert(row.D * 3000 + 1 < I(primes.back()) * primes.back());
    I n = row.D / 2;
    std::vector<I> even = {2};
    for (I p : primes) {
      if (n == 1)
        break;
      int size = int(even.size());
      I x = 1;
      while (n % p == 0) {
        n /= p;
        x *= p;
        for (int h = 0; h < size; ++h)
          even.push_back(even[h] * x);
      }
    }
    assert(n == 1 && int(even.size()) == row.tau);
    for (I d : even) {
      auto [it, inserted] = index.emplace(d, int(divisors.size()));
      if (inserted)
        divisors.push_back(d);
      row.column.push_back(it->second);
    }
  }
  std::printf("%zu %d\n", periods.size(), top);
  std::vector<signed char> x(divisors.size());
  for (int q : primes) {
    if (q < 127)
      continue;
    if (q >= 3000 || q >= 5 * (top + 120))
      break;

    std::fill(x.begin(), x.end(), -1);
    for (const auto &row : periods) {
      int k = std::max(106, 1 + q / 5);
#ifdef PACKING
      k -= needed(row.cost) - 1;
#endif
      if (q <= row.largest || row.tau < k)
        continue;
      int hits = 0;
      for (int h : row.column) {
        if (x[h] < 0)
          x[h] = test(divisors[h] * q + 1, true);
        hits += x[h] != 0;
      }
      if (hits < k)
        continue;
      hits = 0;
      for (int h : row.column) {
        if (x[h] == 1)
          x[h] = 2 * test(divisors[h] * q + 1, false);
        hits += x[h] != 0;
      }
      if (hits < k)
        continue;
      // All centres for this pair agree modulo D / cap.
      I cap = 1;
      for (I p : primes) {
        if (p > row.largest)
          break;
        for (I n = row.D; n % p == 0;) {
          n /= p;
          int smaller = 0;
          for (int h : row.column)
            if (x[h] && n % divisors[h] == 0)
              ++smaller;
          if (smaller < 2 * k - hits)
            break;
          cap *= p;
        }
      }
      std::printf("%d %lld %lld %lld\n", q, row.D, row.cost, cap);
    }
  }
}
