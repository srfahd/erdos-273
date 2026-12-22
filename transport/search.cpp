#include <algorithm>
#include <array>
#include <bitset>
#include <cassert>
#include <cstdio>
#include <iostream>
#include <map>
#include <numeric>
#include <vector>
using namespace std;
using I=long long;
constexpr int L=5040, R=16;
constexpr int C[R]={4,6,10,12,16,18,30,36,40,60,28,42,70,72,112,126};
I H,goal,delta;
int period[R+1],pos[R];
using B=bitset<L>;
map<int,vector<B>> masks;
vector<B>& cols(int g){
 auto&v=masks[g];
 if(v.empty()){
  v.resize(g);
  for(int x=0;x<L;x++)v[x%g].set(x);
 }
 return v;
}
struct Phase { I fee; const vector<B>*v; };
vector<Phase> charges[R+1];
struct Shell { I a,b; B mask{}; };
vector<Shell> rates;
struct Row { int g; B v[6]{}; };
vector<Row> grid;
struct Tag { int d; vector<pair<int,I>> coeff; };
vector<Tag> tags;
vector<pair<B,int>> shifts,other;
void read_data(){
 int n;
 cin>>H>>goal>>delta>>n;
 vector<int> extras(n);
 for(auto&m:extras)cin>>m;
 for(int i=0;i<=R;i++){
  map<int,I> combined;
  auto add=[&](int m){
   assert(H%lcm(m,L)==0);
   combined[gcd(m,L)]+=H/lcm(m,L);
  };
  for(int m:extras)add(m);
  for(int j=i;j<R;j++)add(C[j]);
  for(auto[g,z]:combined)charges[i].push_back({z,&cols(g)});
  if(i==0)period[i]=1;
  else period[i]=lcm(period[i-1],C[i-1]);
 }
 assert(period[R]==L);
 cin>>n;
 while(n--){
  int g;I a,b;cin>>g>>a>>b;
  assert(a>=b && b>=0);
  Shell s{a,b};
  for(int j=0;j<L;j++)if(gcd(j,L)==g)s.mask.set(j);
  rates.push_back(s);
 }
 map<int,int> idx;
 for(int g=1;g<=840;g++)if(840%g==0){
  Row r{g};idx[g]=grid.size();
  for(int j=0;j<L;j++)if(gcd(j/2,8)*gcd(j/3,3)*gcd(j,35)==g)r.v[j%6].set(j);
  grid.push_back(r);
 }
 cin>>n;
 while(n--){
  int d,m;cin>>d>>m;assert(d==2||d==6);
  Tag u{d};
  while(m--){
   int g;I t;cin>>g>>t;
   assert(t>=0);
   u.coeff.emplace_back(idx.at(g),t);
  }
  tags.push_back(std::move(u));
 }
 assert(cin);
 for(auto [p,r]:vector<pair<int,int>>{{2,2},{2,4},{2,8},{3,3},{3,1},{5,1},{7,1},{2,1}}){
  int b=p;
  while(L%(b*p)==0)b*=p;
  int off=0;
  while(off%b!=r)off+=L/b;
  assert(off<L);
  for(int k=p-1;k>0;k--)for(int i=0;i<k;i++){
   B mask;
   for(int x=0;x<L;x++)if(x/r%p==i)mask.set(x);
   shifts.emplace_back(mask,off);
   if(r>1||p>3)other.emplace_back(mask,off);
  }
 }
}
inline B compress(B U,const vector<pair<B,int>>&op){
 for(auto&[m,h]:op){
  B z=U&m&~((U>>h)|(U<<(L-h)));
  U^=z | (z<<h)|(z>>(L-h));
 }
 return U;
}
I pay(B X){
 I tot=0;
 vector<array<int,6>> prices(grid.size());
 for(int i=0;i<grid.size();i++)for(int j=0;j<6;j++)prices[i][j]=(X&grid[i].v[j]).count();
 for(auto&tag:tags){
  I z[6]={};
  for(auto[g,x]:tag.coeff){
   for(int j=0;j<6;j++)z[j]+=x*prices[g][j];
  }
  tot+=tag.d==2?max(z[0]+z[2]+z[4],z[1]+z[3]+z[5]):*max_element(z,z+6);
 }
 return tot;
}
bool ok(int i,int a){
 int d=gcd(C[i],period[i]);
 for(int p:{2,3,5,7})for(int h=p;d%h==0;h*=p){
  unsigned mask=0;
  for(int k=0;k<i;k++)if(C[k]%h==0)mask|=1U<<(pos[k]%h);
  if(mask&(1U<<(a%h)))continue;
  for(int j=a%h-h/p;j>=0;j-=h/p)if(!(mask&(1U<<j)))return false;
 }
 return true;
}
I nodes=0,local=0,leaves=0;
void search(int i,B U,I loss){
 nodes++;
 I need=goal-loss;
 for(auto&entry:charges[i]){
  int low=L;
  for(auto&m:*entry.v){
   low=min(low,int((m&U).count()));if(!low)break;
  }
  need-=entry.fee*low;
  if(need<=0)return;
 }
 if(i>=9){
  B V=compress(U,shifts);
  I full=0,part=0;
  for(auto&s:rates){
    int k=(V&s.mask).count();
    full+=s.a*k;part+=s.b*k;
  }
  if(full>=need)return;
  I save=full;
  if(i>=10){
    local++;
    save=max(save,part+delta-pay(~compress(U,other)));
  }
  need-=save;
  if(need<=0)return;
 }
 if(i==R){
  leaves++;
  printf("%lld",need);for(int a:pos)printf(" %d",a);puts(""); return;
 }
 int m=C[i],g=gcd(m,period[i]);
 auto&v=cols(m);
 I price[L]; I low=H;
 for(int j=0;j<g;j++){
  price[j]=(H/L)*(U&v[j]).count();low=min(low,price[j]);
 }
 for(int j=0;j<g;j++)if(price[j]-low<need&&ok(i,j)){
  pos[i]=j;
  search(i+1,U|v[j],loss+price[j]);
 }
}
int main(){
 read_data();
 search(0,B(),0);
 fprintf(stderr,"visits %lld policies %lld residual %lld\n",nodes,local,leaves);
}
