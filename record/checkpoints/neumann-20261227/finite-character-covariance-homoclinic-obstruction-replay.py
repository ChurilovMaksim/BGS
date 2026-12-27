#!/usr/bin/env python3
"""Exact finite rational controls for the homoclinic covariance counterexample."""
if not __debug__:
    raise RuntimeError("Assertions required")
from fractions import Fraction as Q
L=((3,-4),(-2,3))
def mul(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(len(B)))for j in range(len(B[0])))for i in range(len(A)))
def sub(A,B):return tuple(tuple(a-b for a,b in zip(u,v))for u,v in zip(A,B))
def tr(A):return tuple(zip(*A))
def mp(A,p):
 z=((1,0),(0,1))
 for _ in range(p):z=mul(z,A)
 return z
def mv(A,v):return tuple(sum(A[i][k]*v[k]for k in range(2))for i in range(2))
def tor(x):return min(x%1,(-x)%1)
def dist(a,b):return max(tor(x-y)for x,y in zip(a,b))
cases=0; orbit_checks=0; steps=0
for p in (3,5,7,9,11,13,17,19,23,29,31,41,61):
 D=mp(L,p);A=((D[0][0]-1,D[0][1]),(D[1][0],D[1][1]-1))
 determinant=A[0][0]*A[1][1]-A[0][1]*A[1][0]
 x=(Q(A[1][1],determinant),Q(-A[1][0],determinant))
 assert mv(A,x)==(1,0)
 pts=[tuple(z%1 for z in mv(mp(L,j),x))for j in range(p)]
 assert len(set(pts))==p
 assert all(tuple(z%1 for z in mv(L,pts[j]))==pts[(j+1)%p]for j in range(p))
 near=dist(pts[p//2],(0,0))
 assert near<=Q(1,5**(p//2))  # finite symbolic exponential test
 assert min(dist(pts[0],z)for z in pts[1:]+[(0,0)])>=Q(2,5)
 # Positive trajectory ignores Hadamard plane until after arrival at f0.
 t=p-p//2; j=t
 for _ in range(p-t):
  assert j!=0
  j=(j+1)%p
  steps+=1
 assert j==0
 # Negative trajectory P^-1 then H; last pre-H state is f0.
 j=t
 for i in range(t):
  j=(j-1)%p
  assert (j==0)==(i==t-1)
  steps+=1
 assert j==0
 cases+=1;orbit_checks+=p
# In basis (f*,f0), projection onto f0 and onto H f0.
F=((Q(0),Q(0)),(Q(0),Q(1)))
G=((Q(1,2),Q(-1,2)),(Q(-1,2),Q(1,2)))
assert mul(F,F)==F and mul(G,G)==G
C=sub(mul(F,G),mul(G,F))
assert mul(tr(C),C)==((Q(1,4),Q(0)),(Q(0),Q(1,4)))
print("PASS",cases,"periodic levels",orbit_checks,"exact orbit steps",steps,"collision-path edges; rational commutator squared is I/4")
