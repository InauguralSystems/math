// Follow-up. The two trackers seed from the same geometry-first square.
// Each keeps ONLY its last four positions or last four clock readings.
#define main batch_main
#include "search.cpp"
#undef main
#include <set>
#include <queue>
#include <cmath>
#include <tuple>
struct Mark{double x,y;};
using Memory=array<Mark,4>;
using Record=tuple<double,int,int,int>;
Memory remember(const Hit&h,const vector<P>&v,int scale,bool time){
 Memory out{};
 int id[]={h.i,h.j,h.k,h.l};
 H num[]={h.a,h.b,h.c,h.d},den[]={h.u,h.v,h.u,h.w};
 for(int i=0;i<4;i++){
  int j=id[i];
  double t=double(num[i])/double(den[i]);
  if(time)out[i]={(j+t)/double(v.size()-1),0};
  else out[i]={(v[j].x+(v[j+1].x-v[j].x)*t)/scale,(v[j].y+(v[j+1].y-v[j].y)*t)/scale};
 }
 return out;
}
void follow(Search&s,const vector<P>&v,int scale,const Memory&marks,bool time){
 s.init(v);
 int n=s.n;
 array<vector<pair<double,int>>,4> z;
 for(int k=0;k<4;k++){
  z[k].reserve(n);
  for(int i=0;i<n;i++){
   double dx,dy;
   if(time){
    dx=abs((i+.5)/n-marks[k].x);dx=min(dx,1.-dx);dy=0;
   }else{
    dx=(v[i].x+v[i+1].x)/(2.*scale)-marks[k].x;
    dy=(v[i].y+v[i+1].y)/(2.*scale)-marks[k].y;
   }
   z[k].push_back({dx*dx+dy*dy,i});
  }
  if(k>=2)sort(z[k].begin(),z[k].end());
 }
 // Merge sorted rows of the two matrices of additive scores lazily.
 priority_queue<Record,vector<Record>,greater<Record>> heap;
 for(int k=0;k<2;k++)for(int i=0;i<n;i++)heap.emplace(z[k][i].first+z[k+2][0].first,k,i,0);
 set<pair<int,int>> tested;
 while(!heap.empty()){
  auto [score,k,i,j]=heap.top();heap.pop();
  int a=z[k][i].second,b=z[k+2][j].second;
  if(a>b)swap(a,b);
  if(tested.emplace(a,b).second&&s.test(a,b,true))return;
  if(++j<n)heap.emplace(z[k][i].first+z[k+2][j].first,k,i,j);
 }
}
#ifndef SEED_SWEEP
int main(){
 ifstream f("results/input.txt"); assert(f);
 ofstream out("results/retained.txt");
 string name,series;
 int n,scale;unsigned seed;
 array<Memory,3> previous{}; double highgap=0;
 ofstream flags("results/warnings.csv");flags<<"id,first_gap,previous_max,restarted,accepted_gap,extra_pairs\n";
 while(f>>name>>n>>seed>>scale){
  assert(n<=768&&n>=3&&scale>0);
  vector<P> v(n+1);
  for(int i=0;i<n;i++){f>>v[i].x>>v[i].y;assert(abs(v[i].x)<=1200000&&abs(v[i].y)<=1200000);}
  v[n]=v[0];
  string now=name.substr(0,name.rfind('-'));
  bool first=now!=series;
  series=now;
  auto next=previous;
  if(first)highgap=0;
  double nextgap=0;
  for(int r=-1;r<7;r++)for(int a=0;a<3;a++){
    int mode=(r+a+1)%3;
    auto start=Clock::now();
    Search s;
    if(first)s.run(v,1,seed);else follow(s,v,scale,previous[mode],mode!=1);
    assert(!s.hits.empty());
    next[mode]=remember(s.hits[0],v,scale,mode!=1);
    auto gap=[](const Memory&mem){
     auto d=[](double a,double b){double q=abs(a-b);return min(q,1.-q);};
     return max(d(mem[0].x,mem[2].x),d(mem[1].x,mem[3].x));
    };
    double candidate=0,accepted=0;
    I extra=0;
    if(mode==2){
     candidate=gap(next[mode]);accepted=candidate;
     if(2*candidate<highgap){
       Search restart;
       restart.run(v,2,seed);
       assert(!restart.hits.empty());
       auto other=remember(restart.hits[0],v,scale,true);
       s.pairs+=restart.pairs;s.solves+=restart.solves;s.visits+=restart.visits;extra=restart.pairs;
       if(gap(other)>candidate){
        next[mode]=other;accepted=gap(other);s.hits[0]=restart.hits[0];
       }
     }
     nextgap=max(highgap,accepted);
    }
    auto ns=elapsed(start);
    if(mode==2&&r==0)flags<<name<<","<<candidate<<","<<highgap<<","<<(extra>0)<<","<<accepted<<","<<extra<<"\n";
    if(r>=0)out<<name<<" "<<mode+4<<" "<<r<<" "<<s.pairs<<" "<<s.solves<<" "<<s.visits<<" "<<ns<<" "<<s.hits[0]<<"\n";
  }
  previous=next;highgap=nextgap;
 }
}
#endif
