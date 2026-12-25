// Matched timing of four timestamps, with and without the physical size test.
#define SEED_SWEEP
#include "retain.cpp"
long long width2(const vector<P>&p){
 P a=p[0],b=p[0];
 for(auto q:p){a=low(a,q); b=high(b,q);}
 I w=min(b.x-a.x,b.y-a.y);
 return w*w;
}
bool sufficient(const vector<P>&p,const Hit&h,I w2){
 // Round each displacement toward zero in integer coordinate units. Underestimation is safe.
 P a=p[h.i],b=p[h.k],v=p[h.i+1]-a,u=p[h.k+1]-b;
 auto lower=[&](I t,I x,I y){return I((t*h.u+h.a*x-h.c*y)/h.u);};
 P diff{lower(a.x-b.x,v.x,u.x), lower(a.y-b.y,v.y,u.y)};
 return 2*diff.norm()>=w2;
}
int main(){
 ifstream f("results/input.txt");assert(f);
 ofstream out("results/certified_raw.txt");
 int n,scale;unsigned seed;
 string name,series;array<Memory,2> prev{};
 while(f>>name>>n>>seed>>scale){
  assert(3<=n&&n<=768 && scale>0);
  vector<P> v(n+1);
  for(int i=0;i<n;i++){f>>v[i].x>>v[i].y;assert(abs(v[i].x)<=1200000&&abs(v[i].y)<=1200000);}
  v[n]=v[0];
  string now=name.substr(0,name.rfind('-'));bool first=series!=now;series=now;
  auto next=prev;
  for(int r=-1;r<10;r++)for(int a=0;a<2;a++){
   int m=(r+a+1)%2;
   auto start=Clock::now();
   Search s;
   if(first)s.run(v,1,seed);else follow(s,v,scale,prev[m],true);
   assert(!s.hits.empty());
   I extra=0;bool ok=false;
   if(m){
    auto w=width2(v);
    if(!sufficient(v,s.hits[0],w) && !first){
     Search alt;alt.run(v,1,seed);assert(!alt.hits.empty());
     s.hits[0]=alt.hits[0];s.pairs+=alt.pairs;extra=alt.pairs;
    }
    ok=sufficient(v,s.hits[0],w);
    if(!ok){cerr<<name<<" inconclusive\n";return 2;}
   }
   next[m]=remember(s.hits[0],v,scale,true);
   auto ns=elapsed(start);
   if(r>=0)out<<name<<" "<<m<<" "<<r<<" "<<s.pairs<<" "<<extra<<" "<<ns<<" "<<ok<<" "<<s.hits[0]<<"\n";
  }
  prev=next;
 }
}
