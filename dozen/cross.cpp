#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;
using Z = __int128;
using I = long long;
constexpr int p[] = {2,  3,  5,  7,   11,  13,  17,  19,  23, 29, 31,
                     37, 41, 43, 47,  53,  59,  61,  67,  71, 73, 79,
                     83, 89, 97, 101, 103, 107, 109, 113, 127, 131};
constexpr int a[] = {100, 100, 100, 100, 157, 162, 170, 174, 191, 193,
                     194, 212, 214, 234, 244, 268, 251, 260, 268, 268,
                     268, 268, 268, 268, 268, 268, 268, 268, 268, 268, 268, 268};
constexpr int b[] = {100, 100, 100, 100, 158, 164, 157, 152, 166, 193,
                     194, 228, 246, 257, 260, 265, 200, 203, 240, 240,
                     240, 240, 240, 240, 240, 240, 240, 240, 240, 240, 240, 240};
constexpr I N = 400000000000;
constexpr Z M = Z(1000000000000000000LL) * 1000000;
int j;
using U = uint64_t;
using V = __uint128_t;
// Binary powering in Montgomery form, scanning the exponent from the left.
bool ok(U m) {
  for (int base : p)
    if (base <= 127 && m % base == 0)
      return m == base;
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
// Nodes are the even smooth f <= N and their first crossings (leaves).
// Starting from 2, each child appends a
// factor >= the last one. Subtrees are contiguous in pre-order, ending
// just before index end. Initially x is the single label at f.
struct node {
  int end, x;
};
vector<node> data1;
void build(I n, int i) {
  int id = data1.size();
  data1.push_back({0, int(ok(n * p[j] + 1))});
  if (n <= N)
    for (int k = i; k < j; k++)
      build(n * p[k], k);
  data1[id].end = data1.size();
}
// Add all suffixes of one branch to matching suffixes of another.
void merge_at(int src, int dst) {
  data1[dst].x += data1[src].x;
  for (int x = src + 1, y = dst + 1; y < data1[dst].end;
       x = data1[x].end, y = data1[y].end) {
    assert(x < data1[src].end);
    merge_at(x, y);
  }
}
// At f, visit its children f*p in increasing p. Transfer from f to f*p
// and from f*s to f*p*s for every suffix expressed with primes > p.
// The latter source subtrees are the later siblings of f*p. Their
// destinations begin after skipping the f*p*p child (if any child exists,
// f*p*p comes first). Recursion handles the extra copies of p. All lower
// prime coordinates were already summed in every paired subtree.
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
Z mass = 0, inside = 0, credit = 0, comps = 0, total = 0;
I bordercount = 0;
int idx = 0;
// On entering n with largest prime p[i], h bounds Pr(n divides T) below.
// m bounds the mass of products whose ordered prime list begins with n.
// Each tentative next prime p[r] occurs with conditional chance z/d after
// excluding the previous alternatives. m is updated on each exclusion.
// Higher primes remain unrestricted. At the end m bounds Pr(T = n).
void scan(I n, int i, bool singular, Z m, Z h) {
  const int q = p[j], unit = a[j], count = data1[idx++].x;
  assert(0 <= count && count <= 30000);
  for (int r = i; r < j; r++) {
    int z = (r == i ? (singular ? b[i] : 100) : a[r]), d = 100 * p[r];
    Z wt = m * z / d, hh = h * z / d;
    I f = n * p[r];
    if (f <= N)
      scan(f, r, r != i, wt, hh);
    else {
      mass += wt;
      // Include *every* even divisor of the crossing, including
      // divisors which have themselves crossed the cutoff.
      assert(idx < data1.size());
      credit += wt * min(I(unit) * data1[idx++].x, I(unit - 100) * q);
      total += hh * unit;
      if (!ok(f * q + 1))
        comps += hh * unit;
      bordercount++;
    }
    m = m * (d - z) / d;
  }
  inside += m;
}
int main(int argc, char **argv) {
  assert(argc == 2);
  j = atoi(argv[1]);
  assert(j >= 9 && j <= 31);
  data1.reserve(j == 31 ? 540000000 : j == 30 ? 490000000 : 450000000);
  build(2, 0);
  accumulate(0);
  scan(2, 0, true, M / 2, M / 2);
  assert(idx == data1.size());
  // Every even outcome stops in exactly one finite state or at a crossing.
  // At most j exclusions and floor(log2 N)+1 appended factors including
  // a possible crossing. Thus j+floor(log2 N)+1 <= 70 floors suffice.
  Z err = M / 2 - inside - mass;
  assert(err >= 0 && err <= Z(idx) * 70);
  cout << p[j] << " " << idx << " " << bordercount << " " << I(err) << " "
       << I(mass / 1000000) << " " << I(credit / (100LL * p[j] * 1000000))
       << " " << I(comps / (100LL * p[j] * 1000000)) << " "
       << I(total / (100LL * p[j] * 1000000)) << endl;
}
