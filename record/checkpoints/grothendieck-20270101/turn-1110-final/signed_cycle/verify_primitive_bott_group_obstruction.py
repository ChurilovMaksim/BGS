#!/usr/bin/env python3
if not __debug__:
 raise SystemExit('Refuse optimized mode')
import numpy as np

def monomial_orbits(N):
 # matrix units |i,j><k,l| invariant under diagonal torus require equal unordered pairs.
 labels={(i,j,k,l) for i in range(N) for j in range(N) for k,l in {(i,j),(j,i)}}
 orbits=[]
 while labels:
  v=next(iter(labels)); O={tuple((a+z)%N for a in v) for z in range(N)}
  O|={tuple((-a+z)%N for a in v) for z in range(N)}
  labels.difference_update(O); orbits.append(O)
 assert len(orbits)==N
 assert all({(j,i,l,k) for i,j,k,l in O}==O for O in orbits)
 return len(orbits)
def cartan_det(edges,n):
 from fractions import Fraction as F
 A=[[F(2 if i==j else 0) for j in range(n)] for i in range(n)]
 for i,j,a,b in edges:A[i][j]=-a;A[j][i]=-b
 D=F(1)
 for i in range(n):
  assert A[i][i]
  D*=A[i][i]
  for j in range(i+1,n):
   t=A[j][i]/A[i][i]
   for k in range(i,n):A[j][k]-=t*A[i][k]
 return int(D)
def table():
 A=lambda n:[(i,i+1,1,1) for i in range(n-1)]
 for n in range(2,20):
  assert cartan_det(A(n),n)==n+1
  assert cartan_det(A(n)[:-1]+[(n-2,n-1,2,1)],n)==2
  if n>=4:assert cartan_det(A(n)[:-1]+[(n-3,n-1,1,1)],n)==4
 for n,expected in [(6,3),(7,2),(8,1)]:
  assert cartan_det(A(n-1)+[(2,n-1,1,1)],n)==expected
 assert cartan_det([(0,1,1,1),(1,2,2,1),(2,3,1,1)],4)==1
 assert cartan_det([(0,1,3,1)],2)==1
def bott(N):
 X=np.roll(np.eye(N),1,axis=0); Z=np.diag(np.exp(2j*np.pi*np.arange(N)/N))
 C=X@Z@X.conj().T@Z.conj().T
 return round(np.angle(np.diag(C)).sum()/(2*np.pi)),np.linalg.norm(C-np.eye(N),2)
if __name__=='__main__':
 print('monomial signed invariant dimensions',[(N,monomial_orbits(N)) for N in (3,5,9,17,41)])
 table(); print('classical center Cartan determinant controls PASS')
 print('exact Weyl Bott and norm',bott(41),bott(101))
 assert abs(bott(41)[0])==1
 print('PASS adverse disconnected monomial and Cartan arithmetic; no approximate group rounding claim')
