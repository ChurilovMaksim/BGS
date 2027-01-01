"""Exact homogeneous chronology and Haar exposed monomial diagnostics."""
if not __debug__:
 raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product
from math import comb,factorial,prod
import json
from collections import defaultdict

def mult(A,B):
 C=defaultdict(F)
 for a,u in A.items():
  for b,v in B.items(): C[tuple(x+y for x,y in zip(a,b))]+=u*v
 return {a:u for a,u in C.items() if u}
def scale(A,t):return {a:u*t for a,u in A.items() if u*t}
def add(A,B):
 C=defaultdict(F,A)
 for a,u in B.items(): C[a]+=u
 return dict((a,u) for a,u in C.items() if u)
def powers(A,k,n):
 C={(0,)*n:F(1)}
 for _ in range(k): C=mult(C,A)
 return C

def simplex(n, i, j):return F(factorial(n-1)*factorial(i)*factorial(j),factorial(n+i+j-1))
def alternate(n,p,q):
 return sum((-1)**(a+b)*comb(q,a)*comb(q,b)*simplex(n,p+a,p+b) for a in range(q+1) for b in range(q+1))
def positive(n,p,q):
 if n==2:return simplex(n,p+q,p+q)
 return sum(comb(q,a)*comb(q,b)*F(factorial(n-1)*factorial(p+a)*factorial(p+b)*prod(range(n-2,n-2+2*q-a-b)),factorial(n+2*p+2*q-1)) for a in range(q+1) for b in range(q+1))
def main():
 chronology=exposures=dirichlet=degree=nonvan=0
 for n in (2,3,4):
  for flavor in (0,1,2):
   x=[i+2+flavor*(i+1)**2 for i in range(n)];w=[F(i,sum(x)) for i in x];unit={tuple([0]*n):F(1)}
   M=7;mom=[unit]+[{tuple(j if q==i else 0 for q in range(n)):w[i] for i in range(n)} for j in range(1,M+1)]
   bs=[{}]
   for m in range(1,M+1):
    p=mom[m].copy()
    for i in range(1,m): p=add(p,scale(mult(bs[i],mom[m-i]),-1))
    bs.append(p)
   current=[unit]+[{} for _ in range(M)]
   for k in range(1,M+1):
    current=[{}]+[sum_polys(mult(current[m-i],bs[i]) for i in range(1,m+1)) for m in range(1,M+1)]
    for m in range(k,M+1):
     assert all(sum(x)==m and min(x)>=0 for x in current[m]); degree+=len(current[m])
     for i in range(n):
      expected=comb(m-1,k-1)*w[i]**k*(1-w[i])**(m-k);pure=tuple(m if q==i else 0 for q in range(n)); assert current[m][pure]==expected;chronology+=1
     for ell in (1,2):
      R=powers(current[m],ell,n);d=m*ell;Ai=tuple(d if j==0 else 0 for j in range(n));Aj=tuple(d if j==n-1 else 0 for j in range(n));e=[5**j for j in reversed(range(n))];
      aa=max(R,key=lambda alpha:sum(x*y for x,y in zip(e,alpha)));bb=min(R,key=lambda alpha:sum(x*y for x,y in zip(e,alpha)));assert(aa,bb)==(Ai,Aj)
      assert R[Ai]*R[Aj]>0
      if n<=3 and m<=5:
       transfer=[(a,b) for a,b in product(R,repeat=2) if tuple(x-y for x,y in zip(a,b))==tuple(x-y for x,y in zip(Ai,Aj))];assert transfer==[(Ai,Aj)];exposures+=1
      nonvan+=1
 for n in range(2,12):
  for m in range(1,20):
   for k in range(1,m+1):
    for ell in (1,2,3):
     # check the same exact expectation via signed expansion and independent positive expansion over remaining marks
     p=k*ell;q=(m-k)*ell
     if q>18:continue
     a=alternate(n,p,q);b=positive(n,p,q);assert a==b>0;dirichlet+=1
 print(json.dumps(dict(genuine_chronological_pure_label_coefficients=chronology,homogeneous_all_coefficient_degrees=degree,unique_exact_exponent_pairs=exposures,lattice_exposed_extrema=nonvan,doubly_independent_exact_dirichlet_integrals=dirichlet),sort_keys=True))
def sum_polys(seq):
 C={}
 for p in seq:C=add(C,p)
 return C
if __name__=='__main__':main()
