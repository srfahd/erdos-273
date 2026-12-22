#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <numeric>
#include <vector>

using I = long long;
constexpr int N = 7207200;
int tau[N + 1], idx[N + 1];

std::vector<int> primes;
bool test(I n, bool quick = false) {
  for (I p : primes) {
    if (p * p > n || (quick && p > 223))
      return true;
    if (n % p == 0)
      return false;
  }
  std::abort();
}

int main() {
  std::vector<bool> composite(17000001);
  for (int p = 2; p <= 17000000; ++p)
    if (!composite[p]) {
      primes.push_back(p);
      for (int j = 2 * p; j <= 17000000; j += p)
        composite[j] = true;
    }
  for (int a = 1; a <= N; ++a)
    for (int n = a; n <= N; n += a)
      ++tau[n];
  int top = *std::max_element(tau, tau + N + 1);
  if (top != 432)
    std::abort();
  std::vector<int> ns, ds;
  for (int n = 1; n <= N; ++n)
    if (tau[n] >= 106) {
      ns.push_back(n);
      idx[n] = int(ns.size());
    }
  std::vector<std::vector<int>> divs(ns.size() + 1);
  for (int a = 1; a <= N; ++a) {
    bool used = false;
    for (int n = a; n <= N; n += a)
      if (idx[n]) {
        divs[idx[n]].push_back(int(ds.size()));
        used = true;
      }
    if (used)
      ds.push_back(2 * a);
  }
  std::vector<int> x(ds.size()), y(ds.size());
  // For each prime the two caches use -1 for unknown, 0 for composite,
  // 1 for a survivor of trial division and 2 for a verified prime.
  int checks = 0, hits = 0;
  for (int q = 113; q < 10 * top; ++q)
    if (test(q)) {
      int threshold = std::max(106, q / 10 + 1);
      auto possible = [=](int a, int b) { return std::max(a, b) >= threshold; };
      if (!possible(top, top))
        continue;
      std::fill(x.begin(), x.end(), -1);
      std::fill(y.begin(), y.end(), -1);
      for (int n : ns)
        if (possible(tau[n], tau[n])) {
          int a = 0, b = 0;
          for (int i : divs[idx[n]]) {
            if (x[i] < 0)
              x[i] = test(I(q) * ds[i] + 1, true);
            if (y[i] < 0)
              y[i] = test(I(q) * q * ds[i] + 1, true);
            a += x[i] != 0;
            b += y[i] != 0;
          }
          if (!possible(a, b))
            continue;
          ++checks;
          a = b = 0;
          int l = 1;
          for (int i : divs[idx[n]]) {
            if (x[i] != 0 && (x[i] == 2 || test(I(q) * ds[i] + 1))) {
              x[i] = 2;
              ++a;
              l = std::lcm(l, ds[i]);
            } else
              x[i] = 0;
            if (y[i] != 0 && (y[i] == 2 || test(I(q) * q * ds[i] + 1)))
              ++b, y[i] = 2;
            else
              y[i] = 0;
          }
          if (!possible(a, b))
            continue;
          if (b >= threshold || n < 4000000)
            std::abort();
          int d = 2 * n;
          int left = d;
          for (int p : primes) {
            if (left == 1)
              break;
            if (left % p)
              continue;
            if (p > 19 || (p >= 11 && left % (p * p) == 0))
              std::abort();
            // All pairs of witnesses agree at least modulo D/2.
            if (p == 2 && d % 4) {
              left /= 2;
              continue;
            }
            int smaller = 0;
            for (int i : divs[idx[n]])
              if (d / (p == 2 ? 4 : p) % ds[i] == 0 && x[i] == 2)
                smaller++;
            if (smaller >= 2 * threshold - a)
              std::abort();
            while (left % p == 0)
              left /= p;
          }
          if (left != 1)
            std::abort();
          ++hits;
          std::printf("q=%d D=%d X=%d Y=%d lcm=%d\n", q, 2 * n, a, b, l);
        }
    }
  if (hits != 29)
    std::abort();
  std::printf("max_tau=%d candidates=%zu checks=%d hits=%d\n", top, ns.size(),
              checks, hits);
}
