// Independent polynomial-in-kick-time Hamiltonian integrator over F_p.
// Direct integration divides auxiliary-time coefficients; no interpolation nodes.
#include <array>
#include <cstdlib>
#include <iostream>
#include <vector>
#include <map>
#include <set>
#include <stdexcept>
#include <utility>
#include <algorithm>
using namespace std; using ll=long long; using Q=pair<int,int>;using F=map<Q,int>;
const int NMAX=26; int p,R;
int mmod(ll a){a%=p;return (a<0)?a+p:a;}
int mul(int a,int b){return ll(a)*b%p;}
int powerp(int a,int b){int x=1;for(;b;b>>=1,a=mul(a,a))if(b&1)x=mul(x,a);return x;}
int inv(int x){return powerp(mmod(x),p-2);}
F plusf(F A,const F&B){for(auto [k,b]:B)A[k]=mmod(A[k]+b); return A;}
F sf(F A,int b){for(auto& it:A)it.second=mul(it.second,b); return A;}
F prod(const F&A,const F&B){F C;for(auto [h,a]:A)for(auto [k,b]:B){auto j=Q(h.first+k.first,h.second+k.second);C[j]=mmod(C[j]+mul(a,b));}return C;}
F harmonic(int x,int y,bool s,int I){int v=s?inv(mmod(2LL*I)):inv(2);return {{Q(x,y),v},{Q(-x,-y),s?mmod(-v):v}};}
F potential(int I){F o={{Q(0,0),1}},c7=harmonic(7,0,0,I),c=harmonic(1,0,0,I),s=harmonic(1,0,1,I);auto r=prod(plusf(o,sf(c7,p-1)),plusf(o,c)),h=prod(plusf(o,c7),plusf(o,sf(c,p-1)));auto b=plusf(sf(harmonic(0,1,0,I),p-3),sf(harmonic(0,1,1,I),4));return plusf(plusf(plusf(plusf(c7,sf(r,inv(10))),sf(prod(r,s),inv(100))),sf(o,mmod(-inv(10)))),sf(prod(h,b),inv(500)));}
Q L(Q a){return Q(mmod(3LL*a.first-4LL*a.second),mmod(-2LL*a.first+3LL*a.second));}
Q add(Q a,Q b){return Q(mmod(a.first+b.first),mmod(a.second+b.second));}
int residue(int x,int d){x%=d;return x<0?x+d:x;}
Q Lgrid(Q a,int d){return Q(residue(3*a.first-4*a.second,d),residue(-2*a.first+3*a.second,d));}
struct Harm{int k,l,c,gx,gy;int A[NMAX][NMAX]={},E[NMAX][NMAX]={};};
void solve(int m,int rt,Q root){int D=(m==3?14:8),Droot=(m==3?28:8),I=powerp(rt,Droot/4);auto pot=potential(I);vector<vector<Harm>> H(m);Q z=root;
 for(int i=0;i<m;i++,z=Lgrid(z,D))for(auto [w,c]:pot)if(c){Harm f;f.k=w.first;f.l=w.second;f.c=c;f.gx=mul(mmod(-ll(I)*w.second),c);f.gy=mul(mmod(ll(I)*w.first),c);f.E[0][0]=powerp(rt,residue((Droot/D)*(w.first*z.first+w.second*z.second),Droot));H[i].push_back(f);}
 cout<<m<<" "<<root.first<<" "<<root.second;
 auto report=[&](int n){int d=0;for(auto& list:H)for(auto& h:list){int c=0;for(int k=0;k<=n;k++)c=mmod(c+h.E[n][k]);d=mmod(d+mul(h.c,c));}cout<<" "<<d;};report(0);
 for(int n=1;n<=R;n++){
  Q inc[3][NMAX]={},at[3]={},end[3]={};
  for(int i=0;i<m;i++)for(int k=1;k<=n;k++){int x=0,y=0;for(auto& f:H[i]){x=mmod(x+mul(f.gx,f.E[n-1][k-1]));y=mmod(y+mul(f.gy,f.E[n-1][k-1]));}inc[i][k]={mul(x,inv(k)),mul(y,inv(k))};at[i]=add(at[i],inc[i][k]);}
  for(int i=0;i<m;i++){auto [a,b]=m==3?add(at[i],add(L(at[(i+2)%3]),L(L(at[(i+1)%3])))):add(at[i],L(at[1-i]));end[i]=m==3?Q(mul(mmod(7LL*a+10LL*b),inv(14)),mul(mmod(5LL*a+7LL*b),inv(14))):Q(mul(mmod(2LL*a+3LL*b),inv(4)),mul(mmod(3LL*a+4LL*b),inv(8)));}
  for(int i=0;i<m;i++){inc[i][0]=L(end[(i+m-1)%m]);for(auto& f:H[i]){
   for(int k=0;k<=n;k++)f.A[n][k]=mul(mul(I,n),mmod(ll(f.k)*inc[i][k].first+ll(f.l)*inc[i][k].second));
   for(int j=1;j<=n;j++)for(int a=0;a<=j;a++)for(int b=0;b<=n-j;b++)f.E[n][a+b]=mmod(f.E[n][a+b]+mul(f.A[j][a],f.E[n-j][b]));
   for(int k=0;k<=n;k++)f.E[n][k]=mul(f.E[n][k],inv(n));
  }}report(n);
 }cout<<"\n";
}
int main(int argc,char**argv){if(argc!=5)return 2;p=stoi(argv[1]);int r8=stoi(argv[2]),r28=stoi(argv[3]);R=stoi(argv[4]);if(R>=NMAX||R<1)return 2;
 for(Q z:vector<Q>{{2,0},{2,4},{2,2},{2,6},{2,1},{2,3},{6,1},{6,3}})solve(2,r8,z);
 set<Q> seen;for(int i=0;i<14;i++)for(int j=0;j<14;j++){Q z={i,j};Q a=Lgrid(z,14),b=Lgrid(a,14);if(a==z||seen.count(z)) continue;seen.insert(z);seen.insert(a);seen.insert(b);solve(3,r28,z);}return 0;}
