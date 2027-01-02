"""Independent finite Cartan/Dark rows, GT branch zero count and repeated-root signed minors."""
from collections import Counter
import itertools, math, json, sympy as sp, numpy as np
from fractions import Fraction as R
C=Counter();E={}
def ck(key,p):
 if not p:raise RuntimeError(key)
 C[key]+=1
def dim(l):
 return math.prod(R(l[i]-l[j]+j-i,j-i) for i in range(len(l)) for j in range(i+1,len(l)))
for n in range(2,7):
 H=n-1
 for m in range(n,2*n+2):
  for a,b in itertools.permutations(range(n),2):
   e=sorted((set(range(n))-{a,b})|{a+m,b-m},reverse=True);l=tuple(v-(H-i) for i,v in enumerate(e))
   fixed=sum(dim(h) for h in itertools.product(*(range(s,t+1) for t,s in zip(l,l[1:]))) if sum(h)==sum(l))
   q=fixed/dim(l);c=H-b
   formula=(R(H*m*m,2*m-H+a+c)+a*c)/((m+a)*(m+c))
   ck('explicit_multiplier_via_exact_GT',q==formula)
   ck('strict_minimum_no_equal_holes',q>R(H,2*(m+H)))
for n in range(2,9):
 F=np.exp(2j*np.pi*np.outer(np.arange(n),np.arange(n))/n)/np.sqrt(n)
 for M in range(1,n):
  for p0,q0 in itertools.product(range(1,M+1),repeat=2):
   if p0+q0>n:continue
   for I in itertools.combinations(range(M),p0):
    for J in itertools.combinations(range(M),q0):
     pair=np.linalg.det(F[np.ix_(I,range(p0))])*np.linalg.det(F[np.ix_(J,range(n-q0,n))])
     ck('concrete_simultaneous_Cartan_matrix_element',abs(pair)>1e-14)
     if p0+q0>M:ck('overlap_complement_not_obstruction',abs(pair)>1e-14)
# Closed conjugation integral for the adjoint, even when p+q=2>M=1.
for n in range(2,26):
 for M in range(1,n):
  a=R(M*(n*M-1),n*(n*n-1));b=R(M*(n-M),n*(n*n-1))
  ck('explicit_adjoint_Cartan_coefficient',a+b*n==R(M,n) and n*n*a+n*b==M*M and a>0)
# Repeated eigenphases and nonnormal companion powers, use exact rational arithmetic rather than eigensolver.
for roots in ((1,1,-1),(1,1,-1,-1),(1,1,1,-1,-1)):
 n=len(roots);z=sp.symbols('z');poly=sp.Poly(sp.prod(z-r for r in roots),z);coef=poly.all_coeffs()[1:][::-1]
 T=sp.zeros(n)
 for j in range(n-1):T[j+1,j]=1
 for j in range(n): T[j,n-1]=-coef[j]
 for m in range(n,2*n+2):
  P,Q=T**m,T**-m; tot=n
  for a,b in itertools.permutations(range(n),2):
   v=P[a,a]*Q[b,b]-P[b,a]*Q[a,b];A=sp.eye(n);A[:,a]=P[:,a];A[:,b]=Q[:,b]
   ck('repeated_root_signed_two_column_minor',v==A.det())
   tot+=v
  ck('full_actual_character_sum_repeated',tot==sum(x**m for x in roots)**2)
print(json.dumps({'scope':'exact GT/companion checks plus Fourier Cartan witnesses with overlapping support','counts':dict(sorted(C.items())),'total':sum(C.values())},sort_keys=True,indent=2))
