#!/usr/bin/env python3
"""Independent exact primitive k=2/triangle and light-parity controls."""
from fractions import Fraction as F
from itertools import product
import json,math

def check(x):
    if not x:raise RuntimeError('failed')

def resp(N,m,p,a,b):
 if a+b>N:return 0
 if a+b==N:return a*b*int(m>=p)
 return a*b*int(m==p)+min(max(m-p,0),N-a-b)

def direct_R_triangle(N,m,p,a,b):
 # Multiply by (1-xT)(1-xT')/(1-x)(1-xTT') exact, then apply raw triangle.
 out=0
 for j in range(m-p+1):
  for n in range(m-p-j+1):
   for e,f in product((0,1),repeat=2):
    P=p+j+n+e+f; A=a+j+e;B=b+j+f; sign=(-1)**(e+f)
    if A+B<=N and P==m:out+=sign*A*B
    if A+B<N and P+N-A-B==m:out+=sign*(N-A)*(N-B)
 return out
count=0
for N in (3,5,7,9):
 for m in range(N//2,2*N+1):
  for p in range(0,min(m,4)+1):
   for a,b in product(range(p+1),repeat=2):
    check(resp(N,m,p,a,b)==direct_R_triangle(N,m,p,a,b));count+=1

# True k2 relative transposition raw pair polynomial:
# Z2/(2N²) [(1-T^a)(1-T^b)(1-T'^p)+swap]. Extract output
# normalized by N per Z2. Never assume k2 zero from direct parity.
def row(N,m,d,u=0,v=0,l=0):
 s=0
 for a in range(d,m-d+1):
  for b in range(d,m-a+1):
   p=a+b
   for i,j,k in product((0,1),repeat=3):
    sign=(-1)**(i+j+k);x=i*a+j*b;y=k*p
    s+=sign*(resp(N,m,p+l,x+u,y+v)+resp(N,m,p+l,y+u,x+v))
 return F(s,2*N**3)

# Small exact k2 nonzero counter to old synthetic universal cancellation.
check(row(41,52,1)==F(45,1681));check(row(41,61,1)==0)
# Actual cutoff d and light parity convergence. Pointwise normalized errors scale d/N plus O((u+v+l)/N).
maxerr=0.; cases=0
for N in (61,121,241):
 for m in (round(1.3*N),round(1.5*N),round(1.7*N)):
  for d in (1, max(1,math.ceil(N**(2/3)/4))):
   for u,v,l in ((0,0,0),(1,0,1),(1,1,1),(2,1,3)):
    val=row(N,m,d,u,v,l); pred=F(1,2)*((F(m,N)-F(3,2))**2-F((u+v)%2,4));err=abs(float(val-pred)); maxerr=max(maxerr,err)
    check(err <= 4*(d+u+v+l+1)/N);cases+=1
# Exact integrated parity polynomial. w(t)=16(1-4|t-3/2|)^2.
# Integral centered second moment on both symmetric halves:
# 32*(1/4)^3*∫_0^1 x²(1-x)^2 dx = (1/2)*(1/3−1/2+1/5)=1/60.
intw=F(32,4)*(1-1+F(1,3));int2=F(32,4**3)*(F(1,3)-F(1,2)+F(1,5));check(intw==F(8,3) and int2==F(1,60))
print(json.dumps(dict(status='PASS',raw_R_triangle_exact_cases=count,k2_cutoff_parity_cases=cases,k2_nonzero_example=str(row(41,52,1)),max_abs_asymptotic_error=maxerr,canonical_mass=str(intw),canonical_center_second=str(int2)),sort_keys=True))
