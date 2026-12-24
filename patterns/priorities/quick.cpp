#include <algorithm>
#include <vector>
#include <cmath>
#include <cassert>
#include <cstdio>
using namespace std;
struct Cell{
 double x,y,n,last;
 double t[8][8];
 bool mixed;
};
struct Menu{
 double u[8],v[8],w[8],dp,dq,dr;
 int C,D,E,target;
 double loss(Cell&c,double x,double y){
  double core=max(x,0.)+max(y,0.);
  if(!c.mixed)return core;
  if(x>=0&&y>=0)return core+c.t[1][1];
  double a=0;
  for(int i=1;i<=(y>=0?1:D);i++){
   double b=y<0?y*v[i]:0;
   if(c.t[i][1]+b<=a)continue;
   for(int j=1;j<=(x>=0?1:E);j++)a=max(a,b+(x<0?x*w[j]:0)+c.t[i][j]);
  }
  return core+a;
 }
 double update(Cell&c,int k,double slack){
  double rem=0,skip=0;
  if(k==1&&c.n&&slack>0){
   double budget=min(slack,u[1]*c.n);
   skip=floor(budget/u[1]);rem=budget-skip*u[1];
  }
  auto dx=target==0?v[1]:0,dy=target==1?w[1]:0;
  auto x=c.x-skip*dx,y=c.y-skip*dy;
  double a=(u[k]-rem)*loss(c,x,y);
  if(rem)a+=rem*loss(c,x-dx,y-dy);
  double b=a-c.last;c.last=a;return b;
 }
};
extern "C" void price(const int*par,const double*weights,const int*depths,const int*order,const double*pw,const double*qw,const double*rw,double*out){
 int n=par[0],A=par[1],B=par[2],C=par[3],D=par[4],E=par[5],target=par[6],p=par[7];
 Menu u;
 u.C=C;u.D=D;u.E=E;u.target=target;
 double pure[8]={pw[0]};
 for(int i=0;i<8;i++){u.u[i]=pw[i+1];u.v[i]=qw[i+1];u.w[i]=rw[i+1];if(i)pure[i]=pure[i-1]/p;}
 for(int j=0;j<n;j++)out[j]=0;
 double sums[32][32][8]={};
 for(int a=1;a<=A;a++)for(int b=0;b<=B;b++){
  double r=weights[(a-1)*(B+1)+b];
  if(!r)continue;
  double slack=pw[9];
  Cell v[8]={};
  for(int k=0;k<=C;k++){v[k].x=-qw[9];v[k].y=-rw[9];}
  int done=C+1;
  for(int h=0;h<n;h++){
   int m=order[h];auto s=depths+5*m;
   if(s[0]>a||s[1]>b)continue;
   int c=s[2],d=s[3],e=s[4];
   double change=0;
   if(!d&&!e){
    auto old=slack;
    slack-=pure[c];
    change=max(0.,-slack)-max(0.,-old);
    if(old>0&&v[1].n)change+=u.update(v[1],1,slack);
   }else{
    for(int k=c;k<=C;k++){
     auto &t=v[k];
     if(t.x>=0&&t.y>=0&&slack<=0){
      change+=qw[d+1]*rw[e+1]*u.u[k];continue;
     }
     if(!d||!e){
      if(d)t.x+=u.v[d];
      else t.y+=u.w[e];
      if(c==1&&k==1&&d==1-target&&e==target)++t.n;
     }else{
      t.mixed=true;
      for(int i=1;i<=D;i++)for(int j=1;j<=E;j++)
       t.t[i][j]+=u.v[max(d,i)]*u.w[max(e,j)];
     }
     change+=u.update(t,k,slack);
    }
   }
   out[m]+=change*r;
  }
 }
}
