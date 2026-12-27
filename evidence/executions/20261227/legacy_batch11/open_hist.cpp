#ifdef NDEBUG
#error Verification requires assertions; do not compile with -DNDEBUG.
#endif
// Independent open core histogram rank<=4. Enumerate canonical cycles with fixed first vertex 0.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <vector>
using namespace std;
int rankmod(int K[12][12], int n,int p) {
 int a[12][12]; for(int i=0;i<n;i++) for(int j=0;j<n;j++) a[i][j]=(K[i][j]+4*p)%p;
 int r=0;
 for(int j=0;j<n;j++){
  int i=r;while(i<n&&!a[i][j])i++;
  if(i==n)continue;
  for(int k=j;k<n;k++)swap(a[r][k],a[i][k]);
  int v=1;while(v*a[r][j]%p!=1)v++;
  for(int k=j;k<n;k++)a[r][k]=a[r][k]*v%p;
  for(i=r+1;i<n;i++)if(a[i][j]){int x=a[i][j];for(int k=j+1;k<n;k++)a[i][k]=(a[i][k]-x*a[r][k]+p*p)%p;a[i][j]=0;}
  if(++r>4)return r;
 }
 return r;
}
int main(int argc,char**argv){
 assert(argc==4);int p=atoi(argv[1]),qlo=atoi(argv[2]),qhi=atoi(argv[3]);
 for(int q=qlo;q<=qhi;q++){
  long long h[13]={};int arr[12];for(int i=0;i<q;i++)arr[i]=i;
  do{
   int suc[12];for(int i=0;i<q;i++)suc[arr[i]]=arr[(i+1)%q];
   int e=0;for(int i=0;i<q;i++)e+=(suc[i]==(i+1)%q);
   if(!e||e>4)continue;
   int K[12][12]={};for(int i=0;i<q;i++){int j=(i+1)%q;K[i][j]++;K[j][i]--;j=suc[i];K[i][j]--;K[j][i]++;}
   int pas=0,nactive=0,mask=0;
   for(int i=0;i<q;i++){int d=0;for(int j=0;j<q;j++)d+=(K[i][j]!=0);if(d){nactive++;mask|=1<<i;}else pas|=1<<i;}
   // h=2 implies at most 4 passive vertices, and rank bound; q>10 forces all active.
   if(q>10&&pas)continue;
   if(__builtin_popcount((unsigned)pas)>4)continue;
   // Gaussian elimination for uncompressed forms with rank <= 4.
   int r=rankmod(K,q,p);if(r>4)continue;
   if(r==4&&!pas)h[e]+=12;
   auto add=[&](int i,int j,int k,int l,int wt,int req){
    // union by replacing orbit labels and compress; q<=12.
    int par[12];for(int a=0;a<q;a++)par[a]=a;
    par[j]=i;
    if(k>=0)par[l]=k;
    auto root=[&](int v){while(par[v]!=v)v=par[v];return v;};
    int used=(1<<i)|(1<<j);if(k>=0)used|=(1<<k)|(1<<l);
    if(pas&~used)return;
    int A[12][12]={};
    for(int a=0;a<q;a++)for(int b=0;b<q;b++)if(K[a][b])A[root(a)][root(b)]+=K[a][b];
    if(req==0){for(int a=0;a<q;a++)for(int b=0;b<q;b++)if(A[a][b]%p)return;h[e]+=wt;}
    else if(rankmod(A,q,p)==req)h[e]+=wt;
   };
   for(int i=0;i<q;i++)for(int j=i+1;j<q;j++)add(i,j,-1,-1,-6,2);
   for(int i=0;i<q;i++)for(int j=i+1;j<q;j++)for(int k=j+1;k<q;k++)add(i,j,i,k,8,0);
   for(int i=0;i<q;i++)for(int j=i+1;j<q;j++)for(int k=i+1;k<q;k++)if(k!=j)for(int l=k+1;l<q;l++)if(l!=j)add(i,j,k,l,3,0);
  }while(next_permutation(arr+1,arr+q));
  cout<<p<<" "<<q;for(int e=1;e<=4;e++)cout<<" "<<h[e];cout<<endl;
 }
}
