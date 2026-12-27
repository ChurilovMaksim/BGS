#ifdef NDEBUG
#error "Verification requires assertions; compile without -DNDEBUG."
#endif
#include <iostream>
#include <queue>
#include <vector>
#include <numeric>
#include <cassert>
#include <tuple>
using namespace std;
using L=long long;
bool ge(L a,L b) { if(a>=0&&b>=0)return true;if(a<0&&b<=0)return false;if(a>=0)return a*a>=2*b*b;return 2*b*b>=a*a;}
struct N {L a,b,x;};
struct CMP {bool operator()(N x,N y)const{return (x.a!=y.a||x.b!=y.b)&&ge(x.a-y.a,x.b-y.b);}};
int main(int argc,char**argv){
 L h=stoll(argv[1]),r=stoll(argv[2]),e=stoll(argv[3]),dp=stoll(argv[4]),dm=stoll(argv[5]);
 vector<L>A(h),B(h,0);for(L x=0;x<h;x++)A[x]=h;
 priority_queue<N,vector<N>,CMP> q;A[0]=0;q.push({0,0,0});
 while(!q.empty()){
   auto [a,b,x]=q.top();q.pop();if(a!=A[x]||b!=B[x])continue;
   L dx[4]={1,h-1,r,h-r};for(int j=0;j<4;j++){
     L y=(x+dx[j])%h,c=a+(j<2),d=b+(j>=2);
     if(!ge(c-A[y],d-B[y])){A[y]=c;B[y]=d;q.push({c,d,y});}
   }
 }
 for(L x=0;x<h;x++){
   L y=x*e%h,a=A[x]+A[y],b=B[x]+B[y];
   if(x%dm)assert(ge(a*a+2*b*b-dp*gcd(x,dm),2*a*b));
   if(x%dp)assert(ge(a*a+2*b*b-dm*gcd(x,dp),2*a*b));
   if(x&&x%min(dp,dm)==0){assert(A[x]==A[y]&&B[x]==B[y]);a=A[x];b=B[x];assert(ge(a*a+2*b*b-min(dp,dm),2*a*b));}
 }
 cout<<"exact Dijkstra heights "<<h<<" r "<<r<<" all classes PASS"<<endl;
}
