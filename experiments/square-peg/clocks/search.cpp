// Exact polygon search and timed query ordering. See README for input limits.
#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <random>
#include <string>
#include <vector>
using namespace std;
using I=long long;
using H=__int128;
using Clock=chrono::steady_clock;
I elapsed(Clock::time_point a){return chrono::duration_cast<chrono::nanoseconds>(Clock::now()-a).count();}
string dec(H z){assert(z>=0);string s;do{s+=char('0'+z%10);z/=10;}while(z);reverse(s.begin(),s.end());return s;}
struct P{
 I x,y;
 P operator+(P b)const{return {x+b.x,y+b.y};}
 P operator-(P b)const{return {x-b.x,y-b.y};}
 P R()const{return {-y,x};}
 I norm()const{return x*x+y*y;}
};
I cross(P a,P b){return a.x*b.y-a.y*b.x;}
P low(P a,P b){return {min(a.x,b.x),min(a.y,b.y)};}
P high(P a,P b){return {max(a.x,b.x),max(a.y,b.y)};}
struct Box{
 P lo,hi;
 bool intersects(Box b)const{return lo.x<=b.hi.x && b.lo.x<=hi.x && lo.y<=b.hi.y && b.lo.y<=hi.y;}
};
struct Aff{
 P p,r,s;
 Box box()const{return {p+low({0,0},r)+low({0,0},s),p+high({0,0},r)+high({0,0},s)};}
};
struct Constraint{
 I a,b,c,x,y,z,den;
 int id;
};
struct Hit{int i,j,k,l;H a,b,c,d,u,v,w;};
ostream&operator<<(ostream&o,const Hit&h){
 return o<<h.i<<" "<<dec(h.a)<<"/"<<dec(h.u)<<" "<<h.j<<" "<<dec(h.b)<<"/"<<dec(h.v)
 <<" "<<h.k<<" "<<dec(h.c)<<"/"<<dec(h.u)<<" "<<h.l<<" "<<dec(h.d)<<"/"<<dec(h.w);
}
struct Task{
 I score;
 unsigned tie;
 int i,k;
 bool operator<(const Task&q)const{return score!=q.score?score<q.score:tie<q.tie;}
};
struct Search {
 int n;
 vector<P> p;
 vector<Box> tree;
 vector<Constraint> B,D;
 vector<Hit> hits;
 I pairs=0,solves=0,singular=0,visits=0;
 Box build(int r,int a,int b){
  if(b-a==1){auto x=p[a]+p[a],y=p[b]+p[b];return tree[r]={low(x,y),high(x,y)};}
  int m=(a+b)/2;
  Box l=build(2*r,a,m),h=build(2*r+1,m,b);
  return tree[r]={low(l.lo,h.lo),high(l.hi,h.hi)};
 }
 void init(const vector<P>&v){p=v;n=int(v.size())-1;tree.resize(4*n);build(1,0,n);}
 void query(int r,int i,int j,Box box,const Aff& f,vector<Constraint>&dst){
  ++visits;
  if(!box.intersects(tree[r]))return;
  if(j-i>1){int m=(i+j)/2;query(2*r,i,m,box,f,dst);query(2*r+1,m,j,box,f,dst);return;}
  P x=p[j]-p[i],z=f.p-p[i]-p[i];
  I a=cross(x,f.r),b=cross(x,f.s),c=cross(x,z);
  if(c+min(a,0LL)+min(b,0LL)>0||c+max(a,0LL)+max(b,0LL)<0)return;
  auto coord=[&](P h){return x.x!=0?h.x:h.y;};
  I sg=coord(x)>0?1:-1;
  dst.push_back({a,b,c,sg*coord(f.r),sg*coord(f.s),sg*coord(z),2*sg*coord(x),i});
 }
 bool test(int i,int k,bool early){
  ++pairs;
  P s=p[i]+p[k],z=(p[i]-p[k]).R(),u=p[i+1]-p[i],v=p[k+1]-p[k];
  Aff f{s+z,u+u.R(),v-v.R()},g{s-z,u-u.R(),v+v.R()};
  B.clear();D.clear();
  query(1,0,n,f.box(),f,B);
  if(B.empty())return false;
  query(1,0,n,g.box(),g,D);
  for(auto&r:B)for(auto&t:D){
   int j=r.id,l=t.id;
   if((i==k&&(i==j||i==l))||(j==l&&(j==i||j==k)))continue;
   ++solves;
   H det=H(r.a)*t.b-H(r.b)*t.a,alpha=H(r.b)*t.c-H(r.c)*t.b,gamma=H(r.c)*t.a-H(r.a)*t.c;
   if(!det){
    ++singular;
    // Only inconsistent or independently checked rank-deficient systems are allowed.
    // audit.py checks the full feasible polytope and requires equality to this set.
    continue;
   }
   if(det<0){det=-det;alpha=-alpha;gamma=-gamma;}
   if(alpha<0||gamma<0||alpha>=det||gamma>=det||(i==k&&alpha>=gamma))continue;
   H beta=r.x*alpha+r.y*gamma+r.z*det,bd=r.den*det;
   if(beta<0||beta>=bd)continue;
   H delta=t.x*alpha+t.y*gamma+t.z*det,dd=t.den*det;
   if(delta<0||delta>=dd)continue;
   hits.push_back({i,j,k,l,alpha,beta,gamma,delta,det,bd,dd});
   if(early)return true;
  }
  return false;
 }
 I score(int i,int k,int mode)const{
  if(mode==0)return 0;
  if(mode==1)return max({(p[i]-p[k]).norm(),(p[i+1]-p[k]).norm(),(p[i]-p[k+1]).norm(),(p[i+1]-p[k+1]).norm()});
  auto time=[&](I a){return mode==2?a:a*a*a*a;};
  I period=time(n),lo=time(k)-time(i+1),hi=time(k+1)-time(i);
  return min({2*hi,2*(period-lo),period});
 }
 void run(const vector<P>&v,int mode,unsigned seed){
  init(v);
  vector<Task> heap;heap.reserve(n*(n+1)/2);
  mt19937 rnd(seed);
  for(int i=0;i<n;i++)for(int k=i;k<n;k++)heap.push_back({score(i,k,mode),unsigned(rnd()),i,k});
  make_heap(heap.begin(),heap.end());
  while(!heap.empty()){
   auto r=heap.front();
   if(test(r.i,r.k,true))return;
   pop_heap(heap.begin(),heap.end());heap.pop_back();
  }
 }
};
int main(int argc,char**argv){
 bool timed=argc>1 && string(argv[1])=="time";
 ifstream f("results/input.txt");
 assert(f);
 string name;int n,scale;unsigned seed;
 ofstream log(timed?"results/runs.txt":"results/all.txt");
 while(f>>name>>n>>seed>>scale){
  assert(n>=3&&n<=768);
  vector<P>v(n+1);
  for(int i=0;i<n;i++){f>>v[i].x>>v[i].y;assert(abs(v[i].x)<=1200000 && abs(v[i].y)<=1200000);}
  v[n]=v[0];
  if(!timed){
   Search s;s.init(v);
   for(int i=0;i<n;i++)for(int k=i;k<n;k++)s.test(i,k,false);
   log<<name<<" "<<s.pairs<<" "<<s.solves<<" "<<s.singular<<" "<<s.hits.size()<<"\n";
   for(auto& h:s.hits)log<<h<<"\n";
  }else{
   mt19937 randord(seed+526);
   array<int,4> modes{0,1,2,3};
   for(int r=-1;r<7;r++){
    shuffle(modes.begin(),modes.end(),randord);
    for(int m:modes){
     auto stamp=Clock::now();
     Search s;s.run(v,m,seed);
     auto ns=elapsed(stamp);
     if(s.hits.empty()){cerr<<name<<" missed entirely\n";return 1;}
     if(r>=0)log<<name<<" "<<m<<" "<<r<<" "<<s.pairs<<" "<<s.solves<<" "<<s.visits<<" "<<ns<<" "<<s.hits[0]<<"\n";
    }
   }
  }
 }
 return 0;
}
