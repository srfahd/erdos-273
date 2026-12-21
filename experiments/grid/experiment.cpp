#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdio>
#include <fstream>
#include <map>
#include <numeric>
#include <vector>
using namespace std;
using L = unsigned long long;
constexpr int B = 1058400, MM = 100000000, CUT = 120000, KK = 8;
vector<bool> isp(MM + 1, true);
double realp(L x) {
  if (x <= MM)
    return isp[x];
  if (x % 3 == 0 || x % 5 == 0 || x % 7 == 0 || x % 11 == 0 || x % 13 == 0 ||
      x % 17 == 0 || x % 19 == 0)
    return 0;
  return 5.85 / log(double(x));
}
void add(vector<L> &v, int p, int n) {
  int k = v.size();
  for (int h = 0; h < n; ++h) {
    for (int t = 0; t < k; t++) {
      L x = v[v.size() - k];
      v.push_back(x > 1000000000000000ULL / p ? 1000000000000000ULL : x * p);
    }
  }
}
struct M {
  int key;
  double w;
};
struct Item {
  int d, mask;
  double v, z;
  vector<M> m;
};
struct Stage {
  int p;
  double c;
  vector<Item> items;
  map<pair<int, int>, int> reg;
};
struct Price {
  double a[2][6];
};
Price tariff[B / 6 + 1][2];
vector<Stage> stages;
int main(int argc, char **argv) {
  // argv: Sobol file, schedule (0 or 1), last prime with wider address reuse
  assert(argc == 4);
  const int wideUntil = atoi(argv[3]);
  const int Q = wideUntil < 0 ? 4300 : 997, samples = 32768,
            start = wideUntil < 0 ? 1009 : 11;
  double cc = 1. / .65;
  ifstream pf("prices6");
  int l, d;
  while (pf >> l >> d) {
    for (int i = 0; i < 6; i++)
      pf >> tariff[d][1].a[l][i];
    for (int i = 0; i < 6; i++)
      tariff[d][0].a[l][i % 2] += tariff[d][1].a[l][i];
  }
  for (int p = 2; p * p <= MM; p++)
    if (isp[p])
      for (int i = p * p; i <= MM; i += p)
        isp[i] = false;
  vector<vector<L>> ns(samples, vector<L>{2});
  double em = 1;
  vector<int> idx(samples, 1), mask(samples, 0);
  vector<unsigned> randoms(65536);
  ifstream gen(argv[1], ios::binary);
  for (int p = 2; p <= Q; p++)
    if (isp[p]) {
      gen.read((char *)randoms.data(), (wideUntil < 0 ? 32768 : 65536) * 4);
      assert(gen);
      int limit = p <= wideUntil ? 40000 : 400;
      double C = p < 11 ? 1 : cc;
      if (atoi(argv[2])) {
        if (p == 11)
          C = 1.48;
        else if (p == 13)
          C = 1.49;
        else if (p == 17)
          C = 1.52;
        else if (p == 19)
          C = 1.47;
        else if (p == 23)
          C = 1.61;
        else if (p == 29)
          C = 1.59;
        else if (p == 31)
          C = 1.57;
        else if (p == 37)
          C = 1.60;
      }
      double D = 1 - 1. / C;
      int b = p == 3 ? 2 : 1;
      double E = b + C / (p - 1);
      int jj = stages.size();
      if (p >= start)
        stages.push_back({p, C, {}});
      for (int j = 0; j < samples; ++j) {
        auto &v = ns[j];
        int k = v.size();
        if (p >= start && k > (p <= 43 ? .15 : D) * (p - 1)) {
          double z = 0;
          auto key = [&](int a, int r) {
            if (p > wideUntil)
              return 3 * a + (a % 3 ? 1 : 3);
            auto &d = stages.back().reg;
            auto it = d.find({a, r});
            if (it != d.end())
              return it->second;
            int k = 3 * d.size() + (a % 3 ? 1 : 3);
            if (k > CUT)
              return CUT + (a % 3 ? 1 : 3);
            d[{a, r}] = k;
            return k;
          };
          vector<M> ms;
          double extra[2] = {}, base = .15;
          for (L x : v) {
            double a = x > 1e15 / p ? 2 / log(double(x) * p) : realp(x * p + 1);
            if (a > 0) {
              z += a / p;
              if (x <= limit)
                ms.push_back({key(x, p), a / p});
              else
                extra[x % 3 == 0] += a / p;
            }
          }
          if (z + k * 1. / p / (p - 1) > base)
            for (L x : v)
              for (L r = p * p; r <= 200000; r *= p) {
                double a =
                    (x > 1e15 / r ? 2 / log(double(x) * r) : realp(x * r + 1)) /
                    r;
                if (a > 0) {
                  z += a;
                  if (p <= wideUntil && x <= limit)
                    ms.push_back({key(x, r), a});
                  else
                    extra[x % 3 == 0] += a;
                }
              }
          if (z > base) {
            for (int g : {0, 1})
              if (extra[g] > 0)
                ms.push_back({g ? CUT + 3 : CUT + 1, extra[g]});
            sort(ms.begin(), ms.end(), [](auto &a, auto &b) {
              if ((a.key % 3 == 0) != (b.key % 3 == 0))
                return a.key % 3 == 0;
              return a.key < b.key;
            });
            stages.back().items.push_back({idx[j], mask[j],
                                           em / (double(k) * samples), z,
                                           std::move(ms)});
          }
        }
        double u = randoms[j] * 1. / 2147483648.;
        int t = 0;
        double tail = C;
        for (;;) {
          tail /= p;
          if (u >= tail * (b + t + 1 + 1. / (p - 1)) / E)
            break;
          ++t;
        }
        add(v, p, t + b - 1);
        if (p <= 7 && t)
          for (int r = 0; r < t; ++r)
            if ((B / 6) % (idx[j] * p) == 0)
              idx[j] *= p;
        if (p >= 11 && jj < KK && t)
          mask[j] |= 1 << jj;
      }
      em *= E;
    }

  double total0[2] = {}, total1[2] = {};
  for (auto &s : stages) {
    double C = s.c;
    for (int variant = 0; variant < 1; variant++) {
      int nr = s.p <= wideUntil ? s.reg.size() * 3 : 1203;
      vector<Price> cumulative(nr + 1), dual(nr + 1);
      double current = 0., naive = 0., lb = 0.;
      int reps = s.p <= 53 ? (s.p <= wideUntil ? 32 : 25)
                           : (s.p <= 97 ? 9 : (s.p <= 197 ? 3 : 1));
      for (int step = 0; step < reps; ++step) {
        double residual = 0., lower = 0.;
        for (auto &t : s.items) {
          double val = 1 + C * (t.z - 1);
          if (val <= 0)
            continue;
          struct Bid {
            int key;
            double w, price;
          };
          static Bid bids[CUT + 5];
          int n = 0;
          for (auto &m : t.m) {
            auto a = tariff[t.d][m.key % 3 == 0].a[variant];
            double price =
                m.key <= CUT
                    ? inner_product(a, a + 6, dual[m.key].a[variant], 0.)
                    : *max_element(a, a + 6) * step;
            bids[n++] = {m.key, m.w, price};
          }
          if (step > 0) {
            auto byPrice = [](auto &a, auto &b) { return a.price < b.price; };
            if (s.p <= wideUntil)
              sort(bids, bids + n, byPrice);
            else
              stable_sort(bids, bids + n, byPrice);
          }
          for (int z = 0; z < n; z++) {
            auto m = bids[z];
            double w = min(val, C * m.w);
            val -= w;
            auto a = tariff[t.d][m.key % 3 == 0].a[variant];
            if (m.key <= CUT)
              for (int i = 0; i < 6; i++)
                cumulative[m.key].a[variant][i] += w * a[i] * t.v;
            else
              residual += w * (*max_element(a, a + 6)) * t.v;
            lower += w * m.price * t.v;
            if (val <= 0)
              break;
          }
        }
        lb = max(lb, step ? lower / step : 0.);
        current += residual;
        double cost = current;
        for (int k = 1; k <= nr; k++) {
          auto a = cumulative[k].a[variant];
          int i = max_element(a, a + 6) - a;
          cost += a[i];
          dual[k].a[variant][i] += 1;
        }
        if (!step)
          naive = cost;
        if (step == reps - 1) {
          total0[variant] += naive;
          total1[variant] += cost / reps;
          printf("q %d v%d values %.8f %.8f lb %.8f cumulative %.8f %.8f saved "
                 "%.8f\n",
                 s.p, variant, naive, cost / reps, lb, total0[variant],
                 total1[variant], total0[variant] - total1[variant]);
          fflush(stdout);
        }
      }
    }
  }
}
