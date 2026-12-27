#ifdef NDEBUG
#error Verification requires assertions; do not compile with -DNDEBUG.
#endif
// Independent brute open connected four-port prefix, all advanced permutations.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <vector>
#include <map>
using namespace std;
int rankmod(int K[10][10], int n, int p){
 int A[10][10];for(int i=0;i<n;i++)for(int j=0;j<n;j++)A[i][j]=(K[i][j]%p+p)%p;
 int r=0;
 for(int j=0;j<n;j++){
  int i=r;while(i<n&&!A[i][j])i++;
  if(i==n)continue;for(int k=j;k<n;k++)swap(A[i][k],A[r][k]);
  int u=1;while(u*A[r][j]%p!=1)u++;
  for(int k=j;k<n;k++)A[r][k]=A[r][k]*u%p;
  for(i=r+1;i<n;i++)if(A[i][j]){int u0=A[i][j];for(int k=j+1;k<n;k++)A[i][k]=(A[i][k]-u0*A[r][k]+p*p)%p;A[i][j]=0;}
  if(++r>6)return r;
 }
 return r;
}
struct Part {int a[10],c,nblocks,wt,mask;};
vector<Part> parts;
void gen(int q,int i,int b,int a[]){
 if(i-b>3)return;
 if(i==q){
  int counts[10]={};for(int j=0;j<q;j++)counts[a[j]]++;
  int wc[5]={0,24,-12,16,-33};int wt=24;
  for(int j=0;j<b;j++){if(counts[j]>1)wt=wt*wc[counts[j]]/24;}
  Part P;P.c=q-b;P.nblocks=b;P.wt=wt;P.mask=0;
  for(int j=0;j<q;j++){P.a[j]=a[j];if(counts[a[j]]>1)P.mask|=1<<j;}
  parts.push_back(P);return;
 }
 for(int j=0;j<=b;j++){a[i]=j;gen(q,i+1,b+(j==b),a);}
}
int main(int argc,char**argv){
 assert(argc==4);int p=atoi(argv[1]), qlo=atoi(argv[2]), qhi=atoi(argv[3]);
 map<array<int,4>,int> idx;array<int,4> pp={0,1,2,3};int k=0;do{idx[pp]=k++;}while(next_permutation(pp.begin(),pp.end()));
 for(int q=qlo;q<=qhi;q++){
  parts.clear();int a[10];gen(q,0,0,a);
  long long H[24]={};vector<int> tau(q);for(int i=0;i<q;i++)tau[i]=i;
  do{
   vector<int> ends, starts;
   for(int i=0;i<q;i++)if(tau[i]==(i+1)%q){ends.push_back(i);starts.push_back((i+1)%q);}
   if(ends.size()!=4)continue;
   int cut=0;for(int x:ends)cut|=1<<x;
   // order each first path by its start, ends are naturally shifted; use traversal explicitly.
   sort(starts.begin(),starts.end());map<int,int> owner;int E[4];
   for(int j=0;j<4;j++){int v=starts[j];while(!(cut>>v&1))v=(v+1)%q;E[j]=v;owner[v]=j;}
   int visited=0;array<int,4> pi;bool ok=true;
   for(int j=0;j<4;j++){
    int v=starts[j];while(!(cut>>v&1)){
     if(visited>>v&1){ok=false;break;}visited|=1<<v;v=tau[v];
    }
    if(!ok||visited>>v&1){ok=false;break;}visited|=1<<v;pi[j]=owner[v];
   }
   if(!ok||visited!=(1<<q)-1)continue;
   int K[10][10]={};for(int i=0;i<q;i++){int j=(i+1)%q;K[i][j]++;K[j][i]--;j=tau[i];K[i][j]--;K[j][i]++;}
   int r=rankmod(K,q,p);if(r>6)continue;
   int pas=0;for(int i=0;i<q;i++){bool t=false;for(int j=0;j<q;j++)t|=K[i][j]!=0; if(!t)pas|=1<<i;}
   long long wt=0;
   for(auto &P:parts){
    if((pas&~P.mask)||r+2*P.c<6)continue;
    // connected graph K plus partition, BFS.
    int vis=1;for(;;){int v=vis;for(int i=0;i<q;i++)if(v>>i&1)for(int j=0;j<q;j++)if(K[i][j]||P.a[i]==P.a[j])vis|=1<<j;if(vis==v)break;}
    if(vis!=(1<<q)-1)continue;
    int B[10][10]={};for(int i=0;i<q;i++)for(int j=0;j<q;j++)B[P.a[i]][P.a[j]]+=K[i][j];
    if(rankmod(B,P.nblocks,p)+2*P.c==6)wt+=P.wt;
   }
   if(!wt)continue;
   for(int r=0;r<4;r++){array<int,4> pj;for(int j=0;j<4;j++)pj[j]=(pi[(j+r)%4]-r+4)%4;H[idx[pj]]+=wt;}
  }while(next_permutation(tau.begin(),tau.end()));
  cout<<p<<" "<<q;for(auto v:H)cout<<" "<<v;cout<<endl;
 }
}
