#!/usr/bin/env python3
"""Independent exact matrix algebra check of singleton Taylor partial-trace recovery."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import sympy as sp
import random

def tr2(K,n):
 return sp.Matrix(n,n,lambda i,k:sum(K[i*n+j,k*n+j] for j in range(n))/n)
def tr1(K,n):
 return sp.Matrix(n,n,lambda j,l:sum(K[i*n+j,i*n+l] for i in range(n))/n)
def both(K,n):
 I=sp.eye(n);kr=sp.kronecker_product
 return K-kr(tr2(K,n),I)-kr(I,tr1(K,n))+(sp.trace(K)/(n*n))*sp.eye(n*n)
def matrix(rng,n):
 A=sp.zeros(n)
 for i in range(n):
  A[i,i]=rng.randrange(-5,6)
  for j in range(i+1,n):
   A[i,j]=rng.randrange(-5,6)+sp.I*rng.randrange(-5,6);A[j,i]=sp.conjugate(A[i,j])
 return A-(sp.trace(A)/n)*sp.eye(n)
def run():
 rng=random.Random(921);count=0;averages=0
 for n in range(2,5):
  I=sp.eye(n);kr=sp.kronecker_product
  for _ in range(6):
   arr=[matrix(rng,n) for _ in range(4)];Cs=[]
   for A in arr:
    C=kr(A,I)-kr(I,sp.conjugate(A));Cs.append(C)
    # vectorization in row-major basis |i><j| -> |i> tensor |bar j>
    for i,j in [(0,0),(0,n-1),(n-1,0)]:
     E=sp.zeros(n);E[i,j]=1
     assert (C*sp.Matrix(list(E))-sp.Matrix(list(A*E-E*A))).applyfunc(sp.expand)==sp.zeros(n*n,1)
    assert (tr2(C,n)-A).applyfunc(sp.expand)==sp.zeros(n)
    assert (both(C*C,n)+2*kr(A,sp.conjugate(A))).applyfunc(sp.expand)==sp.zeros(n*n);count+=1
   av=sum(Cs,sp.zeros(n*n))/4
   av2=sum((C*C for C in Cs),sp.zeros(n*n))/4
   assert (tr2(av,n)-sum(arr,sp.zeros(n))/4).applyfunc(sp.expand)==sp.zeros(n)
   assert (both(av2,n)-sum((-2*kr(A,sp.conjugate(A)) for A in arr),sp.zeros(n*n))/4).applyfunc(sp.expand)==sp.zeros(n*n)
   averages+=1
 return count,averages
if __name__=='__main__':print('exact complex Hermitian singleton partial traces / four-score averages:',run())
