#!/usr/bin/env python3
"""Independent full periodic big-integer charge quotient, all ordered two-event paths for true single targets, magnetic Weyl chronology, exact 41-tower endpoints."""
import json,math,itertools as it, numpy as np
from fractions import Fraction as Q
from collections import Counter,defaultdict
cc=Counter();mx={}
def ck(x,k):
 if not x:raise AssertionError(k)
 cc[k]+=1
def near(x,y,k,tol=4e-9):
 e=float(abs(x-y));mx[k]=max(mx.get(k,0),e);ck(e<tol*(1+abs(y)),k)
T=(3,2,4,3);I=(1,0,0,1)
def Mx(M,x):return M[0]*x[0]+M[1]*x[1],M[2]*x[0]+M[3]*x[1]
def MM(A,B):return (A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3])
def powm(A,h):
 R=I
 while h:
  if h%2:R=MM(R,A)
  A=MM(A,A);h//=2
 return R
def add(x,y):return x[0]+y[0],x[1]+y[1]
def sub(x,y):return x[0]-y[0],x[1]-y[1]
def neg(x):return -x[0],-x[1]
def sg(x,y):return x[0]*y[1]-x[1]*y[0]
R={0:4,1:2,-1:2,6:-1,-6:-1,8:-1,-8:-1,7:-2,-7:-2};a={}
for x,y in it.product(range(-9,10),(-1,0,1)):
 if not y:r=2000*(abs(x)==7)+100*R.get(x,0)-400*(x==0);i=5*(R.get(x+1,0)-R.get(x-1,0))
 else:r=-3*R.get(x,0);i=-4*y*R.get(x,0)
 if r or i:a[x,y]=complex(r,i)/4000
for m in (113,127):
 P=[powm(T,j) for j in range(m+1)];A=tuple(I[j]-P[-1][j] for j in range(4));den=A[0]*A[3]-A[1]*A[2];mod=abs(den);ad=(A[3],-A[1],-A[2],A[0])
 def key(x):
  c=Mx(ad,x);return c[0]%mod,c[1]%mod
 cats=[];buckets=defaultdict(list)
 for j,d in it.product(range(m),a):
  z=Mx(P[m-1-j],d);k=key(z);cats.append((j,d,z,k));buckets[k].append((j,d,z))
 ck(len(buckets)==30*m,'full-large-toral-quotient-has-30m-dated-single-types')
 ns=[0,1,m//2,m-2,m-1];D=Counter()
 for tj in ns:
  totals=[]
  for d in a:
   xc=Mx(P[m-1-tj],d);kk=key(xc);first=buckets[kk];second=[];MM0=0
   for j,x,z,k in cats:
    targets=buckets.get(((kk[0]-k[0])%mod,(kk[1]-k[1])%mod),())
    for y0 in targets:
     g,b,y=y0
     second.append((j,x,z,g,b,y));MM0+=int(round(4000*(abs(a[x].real)+abs(a[x].imag))))*int(round(4000*(abs(a[b].real)+abs(a[b].imag))))
   totals.append(MM0)
   for N in (41,101):
    def rel(w):
     v=Mx(ad,sub(w,xc));ck(not(v[0]%den or v[1]%den),'true-physical-affine-reference-closed-integral-relative-path')
     v=(v[0]//den,v[1]//den);h=Mx(P[-1],v);c=sg(w,h)+sg(add(w,h),neg(xc))
     return np.exp(-1j*np.pi*((c)%(2*N))/N)
    one=sum(1j*a[x]*rel(z) for _,x,z in first)
    b2=0j
    for j,x,z,g,b,y in second:
     # Both orderings kept for coincident dates; for distinct dates the chronological order is fixed.
     phase=sg(z,y) if j>=g else sg(y,z)
     b2-=.5*a[x]*a[b]*np.exp(-1j*np.pi*((phase)%(2*N))/N)*rel(add(z,y))
    csum=sum(a[x] for _,x,_ in first)
    near(one,1j*csum,'actual-one-letter-coherent-dated-phase-including-cyclic-seam')
    cap=Q(MM0,2*4000**2);ck(abs(b2)<=float(cap)+1e-14,'full-genuine-complex-second-amplitude-inside-exact-modular-census')
    dc=2*(one.conjugate()*b2).real;co=abs(csum)**2
    ck(co>0 and co+.0025*dc>=co/2 and co-.0025*dc>=co/2,'true-physical-cubic-rate-positive-at-both-signed-edge-kicks')
   D[MM0]+=1
  expected=Counter({85184:4,100136:2,110364:2,113540:8,119280:4,131600:2,139160:4,798752:2,895552:2,899320:2})
  ck(Counter(totals)==expected,'full-quotient-enumeration-returns-exact-all-32-independent-counts')
  ck(sum(Q(x,2*4000**2)**2 for x in totals)<Q(473,100000),'sum-square-directed-author-explicit-curvature-cap')
nu=Q(6603188,4000**2)
for n,want in [(37,Q(24,10**13)),(38,Q(61,10**7))]:
 N=41**n;s=Q(N,10**80);m=Q(7*N,4);eps=Q(1,10**100);D=256000000*m*s**4+16000000*eps*s**3
 L=(D/(1-D)+2*eps)/(2*(1-eps))+36*nu*s*s+Q(161,2)*nu*nu*m*s**4
 ck(L<want and Q(131,10000)*m*s**4<(want-L)**2,'square-directed-full-history-TV-active-literal-level')
ck(Q(5,4)*nu*41**114/10**160>37*10**22,'true-mean-literal38')
print(json.dumps(dict(source='48e5560662afd3871b2bd40f8d9925a131aca7fd640a94bb6cde69092a0238dc',status='PASS',checks=dict(cc),total=sum(cc.values()),max_error=mx),indent=2,sort_keys=True))
