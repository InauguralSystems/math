#define main original_search_main
#include "search.cpp"
#undef main
#include <iomanip>
#include <cmath>
#include <sstream>
int main(){
 ios::sync_with_stdio(false);
 string line;
 cout<<setprecision(17);
 while(getline(cin,line)){
  istringstream data(line);
  int n;
  data>>n;assert(n>=3&&n<=768);
  vector<P> v(n+1);
  for(int j=0;j<n;j++){data>>v[j].x>>v[j].y;assert(data&&abs(v[j].x)<=1200000&&abs(v[j].y)<=1200000);}
  v[n]=v[0];
  Search s;s.init(v);
  for(int i=0;i<n;i++)for(int k=i;k<n;k++)s.test(i,k,false);
  double h=0,d=0;
  for(auto&x:s.hits){
   double a=double(x.a)/double(x.u),c=double(x.c)/double(x.u);
   double z=abs((x.i-x.k+a-c)/n);
   double z2=abs((x.j-x.l+double(x.b)/double(x.v)-double(x.d)/double(x.w))/n);
   h=max(h,max(min(z,1-z),min(z2,1-z2)));
   P f=v[x.i]-v[x.k],g=v[x.i+1]-v[x.i],b=v[x.k+1]-v[x.k];
   d=max(d,hypot(f.x+a*g.x-c*b.x,f.y+a*g.y-c*b.y));
  }
  cout<<h<<" "<<d<<" "<<s.hits.size()<<" "<<s.singular<<" "<<s.solves<<"\n";
  if(s.hits.size() && line[0]==' '){
   for(auto&x:s.hits)cout<<x<<"\n";
  }
  cout.flush();
 }
}
