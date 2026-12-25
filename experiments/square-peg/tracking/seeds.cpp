#define SEED_SWEEP
#include "retain.cpp"
int main(){
 ifstream f("results/input.txt"),file("results/seeds.txt");assert(f&&file);
 ofstream output("results/probe.txt");
 int n,scale,count;
 string name;unsigned seed;
 while(f>>name>>n>>seed>>scale){
  assert(3<=n&&n<=768);
  vector<P> v(n+1);
  for(int i=0;i<n;i++){f>>v[i].x>>v[i].y;assert(abs(v[i].x)<=1200000&&abs(v[i].y)<=1200000);}
  v[n]=v[0];
  file>>count;assert(file);
  for(int k=0;k<count;k++){
   Memory prev{};
   for(auto &z:prev){file>>z.x;assert(file);}
   Search s;
   follow(s,v,scale,prev,true);assert(!s.hits.empty());
   output<<name<<" "<<k<<" "<<s.pairs<<" "<<s.hits[0]<<"\n";
  }
 }
}
