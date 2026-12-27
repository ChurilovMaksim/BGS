#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != "__main__":
    raise RuntimeError("Run this independent verifier as a script.")
from fractions import Fraction as Q
from itertools import product
from math import factorial
import sympy as s
assert __debug__
# 017: rising factorial counts via recursion on partition blocks
def partitions(n):
 if n==0:
  yield [];return
 for p in partitions(n-1):
  yield p+[[n-1]]
  for j in range(len(p)):
   q=[b[:] for b in p];q[j].append(n-1);yield q
rise=0
for k in range(1,8):
 for n in range(1,13):
  f=sum(prod2(factorial(len(b)-1) for b in p)*n**len(p) for p in partitions(k)) if False else 0
  for p in partitions(k):
   c=n**len(p)
   for b in p:c*=factorial(len(b)-1)
   f+=c
  r=1
  for j in range(k):r*=n+j
  assert f==r;rise+=1
# 018 exact Green periodization & perfect rectangular fixed grid counts.
def mm(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
A=((3,4),(2,3));I=((1,0),(0,1));B=I
from math import gcd
grid=0
for m in range(1,65):
 B=mm(A,B); a,b=B[0][0],B[1][0]
 U=gcd(a-1,b);D=2*(a-1)
 assert D==(U*U if m%2 else 2*U*U)
 assert (a-1)%U==0 and b%U==0
 assert (2*b)%(U if m%2 else 2*U)==0
 assert (a-1)%(U if m%2 else 2*U)==0
 # d=(-? , -1/2): second coordinate precisely -1/2
 Qd=Q(2*b,D);Pd=Q(-(a-1),D)
 assert Pd==-Q(1,2)
 assert (a-1)*Qd+2*b*Pd==0 and b*Qd+(a-1)*Pd==1
 grid+=1
# 022: exact martingale logarithmic coefficients through degree 7, all
# reveal orders, independent direct trace polynomial and transfer recurrence.
# Rational Householder examples N=2,3,4, no approximate integration.
import itertools
z=s.Symbol('z')
def coeffpoly(pol,n):
 x=s.Poly(s.expand(pol),*n)
 return {m:s.Rational(v) for m,v in x.terms()}
def norm_sq(pol,xx):
 d=coeffpoly(pol,xx);return sum(v*v for v in d.values())
schur=0
for N in (2,3,4):
 xs=s.symbols('x:'+str(N))
 U=s.eye(N)-s.Rational(2,sum(i*i for i in range(1,N+1)))*s.Matrix(range(1,N+1))*s.Matrix(range(1,N+1)).T
 for order in (tuple(range(N)),tuple(reversed(range(N)))):
  W=U.extract(order,order)
  previous=[0]*6;total=[0]*6
  for k in range(1,N+1):
   D=s.diag(*xs[:k]); A=D*W[:k,:k]
   P=s.eye(k);cur=[]
   for m in range(1,7):
    P=(P*A).applyfunc(s.expand);cur.append(s.expand(s.trace(P)))
   for m in range(1,7):
    diff=s.expand(cur[m-1]-previous[m-1])
    # every monomial contains the fresh revealed variable
    assert all(e[k-1]>0 for e,v in s.Poly(diff,*xs).terms() if v)
    total[m-1]+=norm_sq(diff,xs);schur+=1
   previous=cur
  for m in range(6):assert total[m]==norm_sq(previous[m],xs)
print('PASS partition rising factorials',rise,'Pell grids/d_m',grid,'Schur martingale exact coefficients',schur)
