#!/usr/bin/env python3
if not __debug__:raise RuntimeError('Assertions required; optimized execution unsupported.')
from itertools import combinations,product,permutations
from fractions import Fraction as F
from math import comb
import sympy as sp
import mpmath as mp
import json
mp.mp.dps=160
cx=run=neg=branches=0
for n in range(2,8):
 a=[(n+1-i)*(n-i)//2 for i in range(n)];M=sp.Matrix(n,n,lambda i,j:sp.Rational(1,(2*i+1)+(3*j+2)))
 for j in range(1,n):
  I=list(range(j));J=list(range(j-1))+[j];pr=lambda a,b:M.extract(a,b).det()
  b=pr(I,I);bp=pr(J,J);bm=pr(I[:-1],I[:-1]);bn=pr(list(range(j+1)),list(range(j+1)))
  assert (bp*b-bm*bn)==pr(I,J)*pr(J,I)!=0;cx+=1
  ss=sorted((sum(a[k] for k in c),c) for c in combinations(range(n),j));assert ss[-1][1]==tuple(I) and ss[-2][1]==tuple(J) and ss[-1][0]-ss[-2][0]==a[j-1]-a[j]
  assert all(t<ss[-2][0] for t,c in ss[:-2]);run+=len(ss)
 for k in product((-1,0,1),repeat=n):
  active=[j for j in range(n-1) if k[j]!=k[j+1]]
  if active:
   assert sum(a[j]-a[j+1]==min(a[i]-a[i+1] for i in active) for j in active)==1; branches+=1
# High precision actual eigenvalues of a symmetric positive, algebraic Cauchy matrix.
n=5;a=[10,6,3,1,0];M=sp.Matrix(n,n,lambda i,j:sp.Rational(1,i+j+2));B=[1]+[M.extract(list(range(j)),list(range(j))).det() for j in range(1,n+1)]
def mm(v):return mp.mpf(int(sp.numer(v)))/int(sp.denom(v))
C=[]
for j in range(1,n):
 J=list(range(j-1))+[j];C.append(mm((M.extract(J,J).det()*B[j]-B[j-1]*B[j+1])/B[j]**2))
t=mp.mpf(24);X=mp.matrix([[mp.exp(t*(a[i]+a[j])/2)*mm(M[i,j]) for j in range(n)] for i in range(n)]);vals,_=mp.eigsy(X);zs=[vals[n-1-i] for i in range(n)];num=cancel=0
for j in range(1,n):
 pred=(mp.fprod(zs[:j])/(mm(B[j])*mp.exp(t*sum(a[:j])))-1)*mp.exp(t*(a[j-1]-a[j]));assert abs(pred/C[j-1]-1)<mp.mpf('1e-5');num+=1
for k in product(range(-2,3),repeat=n):
 if len(set(k))<2 or sum(x*y for x,y in zip(k,a))!=0:continue
 active=[j for j in range(n-1) if k[j]!=k[j+1]];ix=min(active,key=lambda j:a[j]-a[j+1]);aa=C[ix]*(k[ix]-k[ix+1]);bprod=mp.fprod((mm(B[j+1])/mm(B[j]))**k[j] for j in range(n));raw=mp.fprod(z**h for z,h in zip(zs,k));emp=(raw/bprod-1)*mp.exp(t*(a[ix]-a[ix+1]));assert abs(emp/aa-1)<mp.mpf('1e-5');cancel+=1
# Equal-gap fully nonsingular UNITARY adversary, not diagonal. Middle eigenvalue of Sym²(SL2) equals one.
x=sp.symbols('x',nonzero=True);a=sp.Rational(3,5);b=sp.Rational(4,5);s=sp.sqrt(2)*a*b
R=sp.Matrix([[a*a,s,b*b],[-s,a*a-b*b,s],[b*b,-s,a*a]])
assert R.T*R==sp.eye(3) and R.det()==1
for j in (1,2,3):
 for p in combinations(range(3),j):
  for q in combinations(range(3),j):assert R.extract(p,q).det()!=0;neg+=1
assert sp.simplify((sp.diag(x,1,1/x)*R-sp.eye(3)).det())==0
B=[sp.Integer(1),R[0,0],R[:2,:2].det(),R.det()];C=[]
for j in (1,2):
 J=list(range(j-1))+[j];C.append(sp.cancel((B[j]*R.extract(J,J).det()-B[j-1]*B[j+1])/B[j]**2))
assert C[0]==C[1]!=0
# Missing crossed minors: diagonal M with distinct gaps allows exact resonances despite simple generator.
a=[10,6,3,1,0];k=[0,1,-2,0,0];assert sum(x*y for x,y in zip(a,k))==0 and len(set(k))>1
print(json.dumps(dict(exact_cross_minor_condensation=cx,all_subset_runnerup_terms=run,signed_unique_active_branches=branches,high_precision_partial_product_defects=num,zero_leading_exponent_true_eigenvalue_ratios=cancel,nonzero_minors_of_equal_gap_unitary_counterexample=neg,exact_equal_gap_middle_eigenvalue=1,actual_diagonal_missing_crossed_minors_countermodel=1),sort_keys=True,indent=2))
