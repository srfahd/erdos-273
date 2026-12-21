#include "shell.h"
// Barrier for the scalar distortion majorant, not for coverings.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
using I = int64_t;
using Wide = __int128;
constexpr int K = 8, GRID = 100000;
constexpr I UNIT = 1000000000000LL, WEIGHT = 10000000;
constexpr I N = 30000000000LL, M = 100000000;
constexpr I TARGET = 89000000000LL;
struct Pair { I a=0, b=0; };
struct Stage {
    int q, width;
    vector<vector<Pair>> t;
};
vector<Stage> stages;
vector<int> primes;

void prepare() {
    vector<bool> prime(M+2,true);
    for (int i=2;i*i<=M+1;i++) if (prime[i])
        for (int j=i*i;j<=M+1;j+=i) prime[j]=false;
    vector<I> ds{2};
    for (int q=2;q<=89;q++) if (prime[q]) {
        if (q>=11) {
            // Z[d] = q^2 times the sum over active projections.
            vector<int> z(ds.size());
            const int r=min(K,int(stages.size())), width=1<<r, R=q*q;
            for (size_t j=0;j<ds.size();j++) {
                I n=ds[j]*q;
                if (n<=M && prime[n+1]) z[j]+=q;
                if (n*q<=M && prime[n*q+1]) z[j]++;
            }
            for (int p:primes) {
                size_t i=0;
                for (size_t j=0;j<ds.size();j++) if (ds[j]%(2*p)==0) {
                    while (ds[i]*p<ds[j]) i++;
                    assert(ds[i]*p==ds[j]);
                    z[j]+=z[i];
                }
            }
            // Row k with q <= k <= R is evaluated at c=R/k.
            // Retain exactly those terms with z>R-k.
            Stage s{q,width,vector<vector<Pair>>(R+1,vector<Pair>(width))};
            for (size_t j=0;j<ds.size();j++) if(z[j]>0){
                int mask=0;
                for(int i=0;i<r;i++) if(ds[j]%stages[i].q==0) mask|=1<<i;
                auto &e=s.t[max(q,R-z[j]+1)][mask];
                I w=(UNIT/ds[j])*sh[ds[j]%5040]/1000000;
                e.a+=w;
                e.b+=w*(z[j]-R);
            }
            for (int k=q+1;k<=R;k++) for (int i=0;i<width;i++) {
                s.t[k][i].a+=s.t[k-1][i].a;
                s.t[k][i].b+=s.t[k-1][i].b;
            }
            stages.push_back(std::move(s));
        }
        primes.push_back(q);
        if (q<89) {
            size_t end=ds.size();
            for(size_t j=0;j<end;j++)
                for(I n=ds[j]*q;n<=N;n*=q) ds.push_back(n);
            sort(ds.begin(),ds.end());
        }
    }
}

using Box=array<int,K>;
I nodes=0, best=UNIT;
bool certify(Box l, Box h) {
    nodes++;if(nodes%100000==0)cerr<<nodes<<"\n";
    array<Wide,1<<K> w{};
    w[0]=WEIGHT;
    int split=-1, span=0;
    I total=0;
    for (int a=0;a<int(stages.size());a++) {
        const auto &s=stages[a];
        const int q=s.q, R=q*q;
        // Enlarge the permitted interval outwards to kink points.
        int lo=q, hi=R;
        if(a<K) {
            lo=R*GRID/h[a];
            hi=(R*GRID+l[a]-1)/l[a];
        }
        auto slope=[&](int k) {
            Wide b=0;
            for(int i=0;i<s.width;i++) b+=w[i]*s.t[k][i].b;
            return b;
        };
        // At c=R/k the left derivative has the sign of slope(k+1).
        while(lo<hi) {
            int k=(lo+hi)/2;
            if (slope(k+1)>0) lo=k+1;
            else hi=k;
        }
        Wide val=slope(lo);
        for(int i=0;i<s.width;i++) val+=w[i]*s.t[lo][i].a*lo;
        assert(val>=0);
        val/=WEIGHT*lo;
        for(int p:primes) if (p<q) val=val*(p-1)/p;
        total+=I(val);
        if(a<K){
            int d=max(0,min(h[a],(R*GRID+lo-1)/lo)-l[a]);
            if (split<0 || I(d)*stages[split].q*stages[split].q>I(span)*R) {
                split=a; span=d;
            }
            for(int i=0;i<s.width;i++){
                w[i+s.width]=w[i]*l[a]/GRID;
                w[i]=w[i]*(q*GRID-l[a])/((q-1)*GRID);
            }
        }
    }
    if(total>TARGET){best=min(best,total);return true;}
    if(split<0 || h[split]-l[split]<2){cerr<<"unresolved "<<total<<"\n";return false;}
    int m=l[split]+min(h[split]-l[split],8*GRID/5)/2;
    Box hl=h,lr=l;hl[split]=lr[split]=m;
    return certify(l,hl) && certify(lr,h);
}
int main(){
    prepare();
    Box l{},h{};
    for(int a=0;a<K;a++){l[a]=GRID;h[a]=GRID*stages[a].q;}
    if(!certify(l,h))return 1;
    cout<<"nodes "<<nodes<<", lower bound "<<best<<"/"<<UNIT<<"\n";
}
