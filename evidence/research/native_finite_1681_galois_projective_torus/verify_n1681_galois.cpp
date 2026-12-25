#include <bits/stdc++.h>
#include <gmpxx.h>
using namespace std;
using u64=uint64_t;
using i64=int64_t;
using Poly=vector<u64>;
u64 P;
u64 powm(u64 a,u64 k){u64 r=1;for(;k;k>>=1,a=a*a%P)if(k&1)r=r*a%P;return r;}
u64 invm(u64 a){if(!a)throw runtime_error("inverse0");return powm(a,P-2);}
void trim(Poly&a){while(!a.empty()&&!a.back())a.pop_back();}
u64 addm(u64 a,u64 b){u64 z=a+b;return z>=P?z-P:z;}
u64 subm(u64 a,u64 b){return a>=b?a-b:a+P-b;}
bool prime(u64 n){if(n<2||n%2==0)return n==2;for(u64 d=3;d*d<=n;d+=2)if(n%d==0)return false;return true;}
vector<int> divs(int n){vector<int> a;for(int d=2;d*d<=n;d++)if(n%d==0){a.push_back(d);while(n%d==0)n/=d;}if(n>1)a.push_back(n);return a;}
u64 root(int n){auto ds=divs(n);for(u64 b=2;b<P;b++){u64 w=powm(b,(P-1)/n);bool ok=true;for(int d:ds)if(powm(w,n/d)==1)ok=false;if(ok)return w;}throw runtime_error("root");}
Poly mul(const Poly&a,const Poly&b,int trunc=INT_MAX){
 if(a.empty()||b.empty()||trunc<=0)return {};
 int n=min<int>(a.size()+b.size()-1,trunc),na=min<int>(a.size(),trunc),nb=min<int>(b.size(),trunc);
 Poly c(n);
 if(min(na,nb)<25){for(int i=0;i<na;i++)for(int j=0;j<nb&&i+j<n;j++)c[i+j]=(c[i+j]+a[i]*b[j])%P;trim(c);return c;}
 // n*P^2 below 2^64, checked by main.
 mpz_class A,B,C;mpz_import(A.get_mpz_t(),na,-1,8,0,0,a.data());mpz_import(B.get_mpz_t(),nb,-1,8,0,0,b.data());C=A*B;
 size_t count;Poly raw(na+nb-1);mpz_export(raw.data(),&count,-1,8,0,0,C.get_mpz_t());
 if(count>raw.size())throw runtime_error("packing overflow");
 for(int i=0;i<n;i++)c[i]=raw[i]%P;
 trim(c);return c;
}
Poly inv_series(Poly f,int n){
 if(f.empty()||f[0]!=1)throw runtime_error("nonunit reciprocal");
 Poly g={1};int k=1;
 while(k<n){k=min(n,2*k);Poly t=mul(f,g,k);t.resize(k,0);for(auto&x:t)x=x?P-x:0;t[0]=addm(t[0],2);g=mul(g,t,k);}
 g.resize(n,0);return g;
}
struct Engine{
 Poly f,fi; int n;
 Engine(Poly F):f(move(F)),n(f.size()-1){if(n<1||f.back()!=1)throw runtime_error("monic");Poly fr=f;reverse(fr.begin(),fr.end());fi=inv_series(fr,n);}
 Poly red(Poly a){
  trim(a);if((int)a.size()<=n)return a;
  int k=(int)a.size()-n;if(k>n)throw runtime_error("poly too long");
  Poly r=a;reverse(r.begin(),r.end());r.resize(k);Poly q=mul(r,fi,k);q.resize(k,0);reverse(q.begin(),q.end());
  Poly prod=mul(q,f,n);a.resize(n,0);prod.resize(n,0);
  for(int j=0;j<n;j++)a[j]=subm(a[j],prod[j]);trim(a);return a;
 }
 Poly mm(const Poly&a,const Poly&b){return red(mul(a,b));}
 Poly powp(Poly a,u64 k){Poly r={1};for(;k;k>>=1){if(k&1)r=mm(r,a);if(k>1)a=mm(a,a);}return r;}
};
Poly monic(Poly a){if(a.empty())return a;u64 c=invm(a.back());for(auto&x:a)x=x*c%P;return a;}
Poly rem_slow(Poly a,const Poly&b){
 if(b.empty())throw runtime_error("rem by zero");
 u64 inv=invm(b.back());int n=b.size()-1;
 for(int k=(int)a.size()-1;k>=n;k--){u64 c=a[k]*inv%P;if(!c)continue;for(int j=0;j<n;j++)a[k-n+j]=subm(a[k-n+j],c*b[j]%P);}
 if((int)a.size()>n)a.resize(n);trim(a);return a;
}
Poly gcdp(Poly a,Poly b){while(!b.empty()){Poly c=rem_slow(a,b);a=move(b);b=move(c);}return monic(a);}
Poly quotient(Poly a,const Poly&b){int d=b.size()-1,k=a.size()-b.size()+1;Poly q(k);u64 inv=invm(b.back());for(int i=k-1;i>=0;i--){u64 c=a[i+d]*inv%P;q[i]=c;for(int j=0;j<=d;j++)a[i+j]=subm(a[i+j],c*b[j]%P);}trim(a);if(!a.empty())throw runtime_error("inexact quotient");trim(q);return q;}
Poly charpoly(int n,u64 w){
 u64 i=powm(w,n),z=powm(w,4),half=invm(2),sininv=invm(2*i%P),i10=invm(10),i100=invm(100),i200=invm(200);
 vector<u64> pw(n),cs(n),sn(n),r(n),diag(n),b2(n);pw[0]=1;for(int j=1;j<n;j++)pw[j]=pw[j-1]*z%P;
 for(int j=0;j<n;j++){u64 b=pw[(n-j)%n];cs[j]=addm(pw[j],b)*half%P;sn[j]=subm(pw[j],b)*sininv%P;}
 for(int j=0;j<n;j++){u64 c=cs[7*j%n];r[j]=subm(1,c)*addm(1,cs[j])%P;diag[j]=subm(addm(addm(c,r[j]*i10%P),r[j]*sn[j]%P*i100%P),i10);}
 int h=(n+1)/2;for(int j=0;j<n;j++){u64 b=r[(j+h)%n]*i200%P;b2[j]=b*b%P;}
 int cut=(n-h)%n;Poly prev={},cur={1};
 for(int k=0;k<n;k++){int j=(cut+1+k)%n;Poly t(cur.size()+1,0);for(int v=0;v<(int)cur.size();v++){t[v+1]=addm(t[v+1],cur[v]);t[v]=subm(t[v],diag[j]*cur[v]%P);}for(int v=0;v<(int)prev.size();v++)t[v]=subm(t[v],b2[(j+n-1)%n]*prev[v]%P);prev=move(cur);cur=move(t);}
 return cur;
}
vector<int> degrees(Poly f){
 int n=f.size()-1;Poly df(n);for(int j=1;j<=n;j++)df[j-1]=(f[j]*j)%P;trim(df);
 Poly sq=gcdp(f,df);if(sq.size()!=1)return {};
 vector<int> out;Poly a={0,1};int d=1;
 unique_ptr<Engine> en=make_unique<Engine>(f);
 while(f.size()>1){
  int deg=f.size()-1;if(deg<2*d){out.push_back(deg);break;}
  a=en->powp(a,P);
  Poly ax=a;ax.resize(max<int>(2,ax.size()),0);ax[1]=subm(ax[1],1);trim(ax);
  Poly g=gcdp(f,ax);int gd=g.size()-1;
  if(gd>0){if(gd%d)throw runtime_error("factor degree mismatch");
    for(int k=0;k<gd/d;k++)out.push_back(d);
    f=quotient(f,g);if(f.size()==1)break;
    en=make_unique<Engine>(f);
    // a may be much longer than new f; use slow remainder once.
    a=rem_slow(a,f);
  }
  d++;
 }
 sort(out.begin(),out.end());if(accumulate(out.begin(),out.end(),0)!=n)throw runtime_error("degree sum");return out;
}

void require(bool ok,const string&what){if(!ok)throw runtime_error(what);}
void prime_and_root(int n,u64 p,u64 w){
 P=p;require(prime(P)&&P>5&&(P-1)%(4*n)==0,"splitting prime");
 require(powm(w,4*n)==1,"root order");
 for(int q:divs(4*n))require(powm(w,4*n/q)!=1,"primitive root");
 require((__uint128_t)n*P*P<((__uint128_t)1<<64),"packing bound");
}
void check_reduction(const Poly&f,int n){
 Engine e(f);Poly p(2*n-1);for(int j=0;j<(int)p.size();j++)p[j]=(j*1234567ull+17)%P;
 require(e.red(p)==rem_slow(p,f),"fast reduction discrepancy");
}
vector<int> small_counts(const Poly&f){
 int n=f.size()-1;Poly df(n);for(int j=1;j<=n;j++)df[j-1]=f[j]*j%P;trim(df);
 require(gcdp(f,df).size()==1,"squarefree small witness");
 Engine e(f);Poly a={0,1};vector<int> counts(4);
 for(int d=1;d<=3;d++){a=e.powp(a,P);Poly x=a;x.resize(max<int>(2,x.size()),0);x[1]=subm(x[1],1);trim(x);
  int dg=gcdp(f,x).size()-1;int num=dg-(d==1?0:counts[1]);require(num>=0&&num%d==0,"factor count");counts[d]=num/d;}
 return counts;
}
int main(){
 const int n=1681;
 struct W{u64 p,w;vector<int> ds;};
 vector<W> witnesses={
 {20173,8,{3,222,250,444,762}},
 {161377,80498,{1,1,3,3,14,17,35,292,1315}},
 {181549,144437,{1,3,3,14,15,25,37,1583}}
 };
 vector<char> sums(n+1,1);
 for(const auto&v:witnesses){
  prime_and_root(n,v.p,v.w);auto f=charpoly(n,v.w);require(f.size()==n+1&&f.back()==1,"characteristic degree");check_reduction(f,n);
  auto ds=degrees(f);require(ds==v.ds,"squarefree factor pattern");
  vector<char> t(n+1,0);t[0]=1;for(int d:ds)for(int j=n;j>=d;j--)t[j]|=t[j-d];
  for(int j=0;j<=n;j++)sums[j]&=t[j];
  cout<<P<<" "<<v.w<<" exact squarefree degrees ";for(int d:ds)cout<<d<<" ";cout<<endl;
 }
 vector<int> common;for(int j=0;j<=n;j++)if(sums[j])common.push_back(j);require(common==vector<int>({0,3,1678,n}),"intersection");
 cout<<"Common invariant subset sizes: 0 3 1678 1681"<<endl;
 const u64 p=262237,w=69192;prime_and_root(n,p,w);auto f=charpoly(n,w);check_reduction(f,n);auto c=small_counts(f);
 require(c==vector<int>({0,0,1,0}),"small factor counts");
 cout<<p<<" "<<w<<" squarefree factor counts degrees 1,2,3: "<<c[1]<<" "<<c[2]<<" "<<c[3]<<endl;
 require(prime(1583)&&1583>41&&1583<=n-3,"Jordan prime guard");
 require(count(witnesses[2].ds.begin(),witnesses[2].ds.end(),1583)==1,"unique Jordan cycle");
 require((n-(int)witnesses[2].ds.size())%2==1,"odd permutation");
 cout<<"PASS transitive, primitive, isolated Jordan prime 1583, odd element"<<endl;
}
