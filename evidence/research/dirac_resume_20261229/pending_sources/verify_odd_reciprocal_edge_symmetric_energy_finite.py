#!/usr/bin/env python3
"""Finite exact-rational and high-precision controls of the reciprocal-energy identities.
No fixed-map asymptotics, CUE Monte Carlo, or infinite-energy claim is certified by these tests.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
import math
import random
import mpmath as mp

def mul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def sub(a,b):return (a[0]-b[0],a[1]-b[1])
def conj(a):return (a[0],-a[1])
def norm(a):return a[0]*a[0]+a[1]*a[1]
def div(a,b):
 c=mul(a,conj(b));d=norm(b);return(c[0]/d,c[1]/d)
def power(a,k):
 if k<0:return power(div((Q(1),Q(0)),a),-k)
 u=(Q(1),Q(0))
 for _ in range(k):u=mul(u,a)
 return u
def summ(xs):
 a=(Q(0),Q(0))
 for x in xs:a=add(a,x)
 return a

def exact_fixture(v):
 n=len(v);X=[(s-1/s)/2 for s in v];T=[(s+1/s)/2 for s in v]
 # t in (-pi,pi), z=(1+iX)^2/(1+X^2), sqrt(z) rational.
 roots=[((1-x*x)/(t*t),2*x/(t*t)) for x,t in zip(X,T)]
 amps=[1/math.prod(2*abs(X[i]-X[j])/(T[i]*T[j]) for j in range(n) if i!=j) for i in range(n)]
 b=[sum((-1)**k*amps[(i-k)%n] for k in range(n))/2 for i in range(n)]
 assert all(x>0 for x in b) and all(amps[i]==b[i-1]+b[i] for i in range(n))
 Pprime=[]
 for i in range(n):
  p=(Q(1),Q(0))
  for j in range(n):
   if i!=j:p=mul(p,sub(roots[i],roots[j]))
  Pprime.append(p);assert norm(p)*amps[i]**2==1
 for k in range(n-1):assert summ(div(power(z,k),p) for z,p in zip(roots,Pprime))==(Q(0),Q(0))
 C=[div(power(z,n-1),p) for z,p in zip(roots,Pprime)]
 assert summ(C)==(Q(1),Q(0))
 h=[(Q(1),Q(0))]+[(Q(0),Q(0))]*12
 for z in roots:
  for j in range(1,len(h)):h[j]=add(h[j],mul(z,h[j-1]))
 sqrtz=[(1/t,x/t) for x,t in zip(X,T)]
 for k in range(len(h)):
  assert summ(mul(c,power(z,k)) for c,z in zip(C,roots))==h[k]
  u=summ(mul(((-1)**(j+1)*amps[j],Q(0)),power(sqrtz[j],2*k+n)) for j in range(n))
  assert norm(u)==norm(h[k])
 # Exact Hardy radial norm from partial fractions.
 for r in (Q(1,4),Q(3,5),Q(7,8)):
  s=summ(div(mul(C[i],conj(C[j])),sub((Q(1),0),mul((r*r,0),mul(roots[i],conj(roots[j]))))) for i in range(n) for j in range(n))
  assert s[1]==0 and s[0]>=1/(1-r**(2*n))
 # Exact p-weighted coupling row and harsh jump checks.
 Z=sum(x*x for x in amps);S=sum(x*x for x in b);assert Z>=2*S and Z<=4*S
 w=[b[i]*min(amps[i],amps[(i+1)%n]) for i in range(n)]
 assert all(w[i-1]+w[i]<=amps[i]**2 for i in range(n))
 assert 6*sum(w)>=2*Z
 return roots,amps,b

def mpc(z):return mp.mpc(mp.mpf(z[0].numerator)/z[0].denominator,mp.mpf(z[1].numerator)/z[1].denominator)
def mq(a):return mp.mpf(a.numerator)/a.denominator

def numerical_energy(v, roots, amps, b):
 n=len(v);theta=[2*mp.atan(mq((s-1/s)/2)) for s in v];gs=[theta[i+1]-theta[i] for i in range(n-1)]+[theta[0]+2*mp.pi-theta[-1]]
 Z=sum(mq(a)**2 for a in amps);E=sum(g*mq(y)**2 for g,y in zip(gs,b));assert E>=mp.pi/(2*n*n)-mp.mpf('1e-42');assert E<=4*Z/n+mp.mpf('1e-42')
 zz=[mpc(x) for x in roots];c=[zz[i]**(n-1)/mp.fprod(zz[i]-zz[j] for j in range(n) if j!=i) for i in range(n)];cur=list(c);s=mp.mpf(0);M=800
 for m in range(M):
  s+=abs(sum(cur))**2/(mp.mpf(n)/2+m)**2
  cur=[a*z for a,z in zip(cur,zz)]
 assert s<=mp.pi*E+mp.mpf('1e-39') and mp.pi*E-s<=2*mp.pi*Z/(M+mp.mpf(n)/2)+mp.mpf('1e-39')
 for i,g in enumerate(gs):
  x=theta[i]+g/2
  P=mp.fprod(abs(mp.exp(1j*x)-z) for z in zz)
  cN=mp.gamma(mp.mpf(n)/2)/(mp.sqrt(mp.pi)*mp.gamma(mp.mpf(n+1)/2))
  assert mq(b[i])*P<=min(cN,mp.tan(g/4))+mp.mpf('1e-40')
 # Check vertical contour at a well-separated midpoint (absolute convergence).
 i=max(range(n),key=lambda j:gs[j]);x=theta[i]+gs[i]/2;J=mp.quad(lambda y: mp.re(1/mp.fprod(2*mp.sin((x+1j*y-t)/2) for t in theta)),[0,1,3,8,mp.inf])/mp.pi
 assert abs(abs(J)-mq(b[i]))<=mp.mpf('1e-37')*max(1,mq(b[i]))

def main():
 mp.mp.dps=55;rng=random.Random(2243);count=0
 for n in (3,5,7,9):
  for _ in range(8):
   v=sorted(Q(j,13) for j in rng.sample(range(1,120),n));det=exact_fixture(v);count+=1
   if _==0:numerical_energy(v,*det)
  # Three nearly coincident nodes, exact fractions, and large wrap gap.
  v=[Q(1),Q(1)+Q(1,10**5),Q(1)+Q(2,10**5)]+[Q(j+2) for j in range(n-3)];det=exact_fixture(v);count+=1
  if n==3:numerical_energy(v,*det)
 # Finite check of the min(m,k) covariance rearrangement (no random law inferred).
 for n in (3,5,9,21):
  a=Q(n,2);u=[1/(a+j)**2 for j in range(20)];s=sum(min(i,j)*u[i]*u[j] for i in range(20) for j in range(20));t=sum(sum(u[k:])**2 for k in range(1,20));assert s==t
 print(f'PASS: {count} exact circular rational fixtures; 5 high-precision energy/contour and midpoint checks; 4 exact covariance-tail rearrangements. Scoped finite controls only.')
if __name__=='__main__':main()
