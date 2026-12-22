#include <algorithm>
#include <array>
#include <cassert>
#include <climits>
#include <cstdio>
#include <cstdlib>
#include <numeric>
#include <vector>
#include <fstream>
#include <map>
using namespace std;
using i64 = long long;
using w128 = __int128;
constexpr int W = 3 * 5 * 7 * 11 * 13, L = 5760, K = 32;
constexpr i64 S = 1000000000000000000LL;
using row = array<i64, L>;
void out(w128 x) {
  assert(x >= 0);
  if (x >= 10)
    out(x / 10);
  putchar('0' + x % 10);
}
struct Price { i64 beta, extra, den; };
map<i64,Price> prices;
void read() {
    ifstream in("prices.txt");
    i64 g,d,v;
    const i64 weights[] = {10000,0,8700,9784,9570,8708};
    while(in>>g>>d){
        i64 b=0,a[2]={};
        for(int i=0;i<6;i++) {
            if(!(in>>v)) abort();
            i64 w=weights[i]*v;
            b=max(b,w);
            a[i%2]+=w;
        }
        prices[g]={b,max(a[0],a[1])-b,10000*d};
    }
    assert(prices.size()==135);
}
i64 discount(i64 s,i64 wt) {
    constexpr i64 scale=9*2419200000LL;
    auto price=[](i64 x){return prices.at(gcd(x,176400LL));};
    i64 z=0;
    if(s%3==0) {
        auto [b,e,d]=price(s/6);
        assert(scale%d==0);
        z=6*b*(scale/d);
    } else {
        for(int f:{1,3,9}) {
            auto [b,e,d]=price(s/2*f);
            assert(scale%(d*f)==0);
            z+=(f==9 ? 3 : 2)*e*(scale/(d*f));
        }
    }
    assert(z>=0 && z<=scale);
    return (w128(wt)*z+scale-1)/scale;
}
template <int P, int V> void compute() {
  // P and V are the number of phase lanes for 17 and 19.
  // V=1 retains the upper band with no 19 test.
  // V=2 uses two identical lanes for the lower band with no 19 test.
  constexpr int D=P*V;
  constexpr int M=V==1 ? 6000 : 1250;

  constexpr i64 cutoff = 100000000LL;
  constexpr i64 cap = (V==1?100000000000000LL:cutoff);
  vector<i64> ns{2};
  for (int p : {2, 3, 5, 7, 11, 13}) {
    int l = ns.size();
    for (int i = 0; i < l; i++)
      for (i64 x = ns[i]; x <= cap / p;) {
        x *= p;
        ns.push_back(x);
      }
  }
  sort(ns.begin(), ns.end());
  int n = ns.size();
  vector<pair<int, int>> steps;
  using packet = array<unsigned short, D>;
  vector<packet> tmp(n);
  vector<int> ri(n);
  vector<i64> wt(n);
  for (int p : {2, 3, 5, 7, 11, 13})
    for (int i = 0; i < n; i++)
      if (ns[i] % (2 * p) == 0)
        steps.emplace_back(i, lower_bound(ns.begin(), ns.end(), ns[i] / p) -
                                  ns.begin());
  for (int i = 0; i < n; i++) {
    ri[i] = ns[i] % W;
    w128 a = S, b = ns[i];
    for (int p : {2, 3, 5, 7, 11, 13}) {
      int c = p == 11 ? 148 : p == 13 ? 149 : 100;
      a *= ns[i] % p == 0 ? c * (p - 1) : 100 * p - c;
      b *= 100 * p;
    }
    assert(a > 0 && b > 0 && (a + b - 1) / b <= S);
    wt[i] = (a + b - 1) / b;
    if (!prices.empty()) wt[i] = discount(ns[i],wt[i]);
    if constexpr(V==1) if(ns[i]<=cutoff) wt[i]=0;
  }
  // Bound every intermediate divisor count before narrowing to unsigned short.
  vector<int> counts(n, 1);
  for (auto [i, k] : steps)
    counts[i] += counts[k];
  assert(*max_element(counts.begin(), counts.end()) <= USHRT_MAX);
  vector<row> phi(M + 1);
  int good[W], pos[W] = {};
  vector<int> units;
  for (int i = 0; i < W; i++) {
    good[i] = (gcd(i + 1, W) == 1);
    if (gcd(i, W) == 1) {
      pos[i] = units.size();
      units.push_back(i);
    }
  }
  assert(units.size() == L);
  i64 n17[17] = {};
  for (int j = 1; j < 17; j++)
    for (int k = 1; k < 17; k++)
      if ((1 + j * k) % 17 == 0)
        n17[j] = k - 1;
  vector<packet> mask(n);
  for (int i = 0; i < n; i++) {
    mask[i].fill(1);
    for(int u=0;u<P;u++)for(int v=0;v<V;v++){
       if(P>1 && u==n17[ns[i]%17])mask[i][u*V+v]=0;
       if(V>2 && (1+ns[i]*(v+1))%19==0)mask[i][u*V+v]=0;
     }
  }
  w128 third = 0;
  for (int j = 0; j < L; j++) {
    int r = units[j];
    for (int i = 0; i < n; i++)
      tmp[i] = good[ri[i] * r % W] ? mask[i] : packet{};
    for (auto [i, k] : steps)
      for (int h = 0; h < D; h++)
        tmp[i][h] += tmp[k][h];
    vector<array<i64, M + 1>> mass(D);
    for (int i = 0; i < n; i++) {
      for (int h = 0; h < D; h++) {
        assert(tmp[i][h] <= M);
        mass[h][tmp[i][h]] += wt[i];
      }
    }
    for (int h = 0; h < D; h++) {
      i64 a = 0, b = 0;
      w128 tx = 0;
      for (int i = M; i >= 0; i--) {
        phi[i][j] = max(phi[i][j], b);
        a += mass[h][i];
        b += a;
        tx += w128(mass[h][i]) * i * i * i;
      }
      third = max(third, tx);
    }
  }
  // nu[k][i] bounds the expected number of middle divisors in residue i
  // when the middle component is squarefree with exactly k primes.
  vector<row> nu(K + 1);
  nu[0][0] = S;
  for (int p = 23; p < 500; p++) {
    bool prime = true;
    for (int d = 2; d * d <= p; d++)
      if (p % d == 0)
        prime = false;
    if (!prime)
      continue;
    int a = 20, b = 13;
    if (p <= 37) {
      b = 100;
      a = p == 19 ? 147 : p == 23 ? 161 : p == 29 ? 159 : p == 31 ? 157 : 160;
    }
    vector<int> idx(L);
    for (int i = 0; i < L; i++)
      idx[pos[units[i] * p % W]] = i;
    i64 den = b * p * p;
    for (int k = K; k >= 0; k--)
      for (int i = 0; i < L; i++) {
        w128 s = w128(nu[k][i]) * (b * p - a) * p;
        if (k)
          s += (w128(nu[k - 1][i]) + nu[k - 1][idx[i]]) * a * (p - 1);
        assert((s + den - 1) / den <= LLONG_MAX);
        nu[k][i] = (s + den - 1) / den;
      }
  }
  printf("-2 0 ");
  out(third);
  puts("");
  // Comonotone rearrangement followed by a discrete convex decomposition.
  for (auto &n : nu)
    sort(n.rbegin(), n.rend());
  for (auto &p : phi)
    sort(p.rbegin(), p.rend());
  for (int k = -1; k <= K; k++) {
    vector<w128> Q(M + 2);
    for (int t = 0; t < M; t++) {
      if (k == -1)
        Q[t] = w128(phi[t][0]) * S;
      else
        for (int i = 0; i < L; i++)
          Q[t] += w128(phi[t][i]) * nu[k][i];
    }
    for (int j = 1; j <= M; j++) {
      w128 w = Q[j - 1] + Q[j + 1] - 2 * Q[j];
      if (w > 0) {
        printf("%d %d ", k, j);
        out(w);
        puts("");
      }
      assert(w >= 0);
    }
  }
}

int main(int argc, char **argv) {
  if (argc != 2 && argc != 3)
    return 1;
  if (argc==3) read();
  int p = atoi(argv[1]);
  if (p == 13)
    compute<1,1>();
  else if (p == 17)
    compute<16,1>();
  else if (p == 19) compute<16,18>();
  else if (p == 119) compute<1,18>();
  else if (p == 117) compute<16,2>();
  else if (p == 113) compute<1,2>();
  else return 1;
}
