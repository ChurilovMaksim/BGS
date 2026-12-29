#!/usr/bin/env python3
"""Independent actual small-N native path/transfer replay and exact force tests."""
import itertools as it
import mpmath as mp
from math import gcd,isqrt
mp.mp.dps=112

def need(p,m):
 if not p:raise RuntimeError(m)
def close(a,b,t,m):need(abs(a-b)<t,m)
def roots(N,h):return mp.exp(2j*mp.pi*(h%N)/N)
def native(N):
 i2=pow(2,-1,N);i8=pow(8,-1,N);r={0:mp.mpf(1),-1:mp.mpf('.5'),1:mp.mpf('.5'),-7:mp.mpf('-.5'),7:mp.mpf('-.5'),-6:mp.mpf('-.25'),6:mp.mpf('-.25'),-8:mp.mpf('-.25'),8:mp.mpf('-.25')};em=(-mp.mpf(3)-4j)/5;A=mp.matrix(N);M=mp.matrix(N)
 for j,k in it.product(range(N),repeat=2):M[j,k]=roots(N,-i8*(3*j*j-2*j*k+3*k*k))/mp.sqrt(N)
 for k in range(-9,10):
  b=r.get(k,0);base=(mp.mpf(1)/2 if abs(k)==7 else 0)+mp.mpf(b)/10+(r.get(k-1,0)-r.get(k+1,0))/(mp.mpc(0,200))-(mp.mpf(1)/10 if k==0 else 0)
  for l,g in [(0,base),(1, b*((-1)**(k%2))*em/200),(-1,b*((-1)**(k%2))*mp.conj(em)/200)]:
   for j in range(N):A[j,(j+l)%N]+=g*((-1)**((k*l)%2))*roots(N,k*(j+i2*l))
 need(mp.norm(A-A.H)<mp.mpf('1e-105'),'non-Hermitian literal A');U=mp.expm(1j*N*mp.mpf('1e-80')*A)*M;need(0<mp.norm(U-M)<mp.mpf('1e-75'),'literal kick incorrectly omitted or huge');need(mp.norm(U.H*U-mp.eye(N))<mp.mpf('1e-104'),'nonunitary physical transfer');return U

def force(d,N):return tuple((6*d[t]-d[t-1]-d[(t+1)%len(d)])%N for t in range(len(d)))
def direct(U,n,K):
 m=len(K);by={};States=[[(i,i) for i in range(n)]+list(k) for k in K]
 for w in it.product(*States):
  if all(i==j for i,j in w):continue
  val=mp.mpc(1)
  for t,(i,j) in enumerate(w):k,l=w[(t+1)%m];val*=U[k,i]*mp.conj(U[l,j])
  r=force(tuple(j-i for i,j in w),n);by[r]=by.get(r,0)+val
 return by

def trace(A):return sum(A[i,i] for i in range(A.rows))
def compressed(U,n,K,v):
 m=len(K);u=force(v,n);ss=[[(i,i) for i in range(n)]+list(k) for k in K];T=mp.eye(len(ss[0]));B=mp.matrix([[abs(U[i,j])**2 for j in range(n)] for i in range(n)])
 for t in range(m):
  A=mp.matrix([[U[x,k]*mp.conj(U[y,l])*roots(n,u[t]*(l-k)) for k,l in ss[t]] for x,y in ss[(t+1)%m]]);T=A*T
 return trace(T)-trace(B**m)
def mu(n):
 a=n;s=1;p=2
 while p*p<=a:
  if a%p==0:
   a//=p;s=-s
   if a%p==0:return 0
  p+=1
 return -s if a>1 else s

def main():
 chars=0;pack=0
 for n in (3,5):
  U=native(n)
  for m in (2,3):
   K=[{((t+1)%n,(2*t+2)%n),((t+2)%n,t%n)}-{(i,i) for i in range(n)} for t in range(m)];by=direct(U,n,K);Y=[];allvs=list(it.product(range(n),repeat=m))
   for v in allvs:
    val=sum(w*roots(n,sum(u*a for u,a in zip(v,r))) for r,w in by.items());Y.append(val);chars+=1
    if n==3 or sum(v)%max(2,n)==0:close(val,compressed(U,n,K,v),mp.mpf('1e-98'),'true force-transform trace mismatch')
   close(sum(abs(a)**2 for a in Y)/len(Y),sum(abs(w)**2 for w in by.values()),mp.mpf('1e-96'),'Parseval or normalization');pack+=1
 divs=0
 for m in range(1,11):
  for r in it.product(range(2),repeat=m):
   periods=[p for p in range(1,m+1) if m%p==0 and all(r[t]==r[(t+p)%m] for t in range(m))];need(sum(mu(m//p) for p in periods)==int(min(periods)==m),'false primitive cut');divs+=1
 deck=0;n=41**70
 for m in range(1,13):
  for r0 in range(101):
   d=[((r0+7)*(i+1)**3-13*i*r0)%10001-5000 for i in range(m)];h=gcd(4,3**m-1);r=[6*d[t]-d[t-1]-d[(t+1)%m] for t in range(m)];need(all(9*abs(z)*10**75<n for z in d),'fixture outside literal small-difference');need(all(abs(z)*10**75<n for z in r),'actual threshold fail');need(sum(3**(m-t)*z for t,z in enumerate(r))%h==0,'deck obstruction');need(not (not any(r) and any(d)),'zero integer force');deck+=1
 print(f'PASS {chars} native-force Fourier coefficients at N=3,5, m=2,3 (all N=3 and sampled N=5 independently via compressed trace); {pack} whole-profile Parseval/diagonal subtractions; {divs} exact binary primitive Möbius profiles; {deck} nonwrapped actual-threshold deck fixtures on 41^70. 112-digit literal kick used, not set to bare. No native asymptotic inferred.')
if __name__=='__main__':main()
