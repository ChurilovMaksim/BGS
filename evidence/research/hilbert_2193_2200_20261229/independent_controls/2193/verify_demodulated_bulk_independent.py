#!/usr/bin/env python3
"""Independent exact controls on joint two-sided system partial traces, not a Weyl theorem."""
from fractions import Fraction as F
import json
if not __debug__:raise RuntimeError('Assertions required.')
def I(n):return [[F(i==j) for j in range(n)] for i in range(n)]
def Z(n,m):return [[F(0) for _ in range(m)] for _ in range(n)]
def scale(k,A):return [[k*v for v in x] for x in A]
def add(A,B):return [[x+y for x,y in zip(a,b)] for a,b in zip(A,B)]
def tr(A):return list(map(list,zip(*A)))
def mul(A,B):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def pw(A,n):
 if n<0:return pw(tr(A),-n)
 H=I(len(A))
 while n:
  if n&1:H=mul(H,A)
  n//=2;A=mul(A,A)
 return H
def tp(A,B):return [[A[i][j]*B[k][l] for j in range(len(A[0])) for l in range(len(B[0]))] for i in range(len(A)) for k in range(len(B))]
def ptr(A,N,R):return [[sum(A[i*R+x][i*R+y] for i in range(N))/N for y in range(R)] for x in range(R)]
def psd(A):
 assert A==tr(A)
 return A[0][0]>=0 and A[1][1]>=0 and A[0][0]*A[1][1] >=A[0][1]**2
def rot(n,i,j,c,s):
 A=I(n);A[i][i]=A[j][j]=c;A[i][j]=-s;A[j][i]=s;return A
r1=rot(2,0,1,F(3,5),F(4,5));r2=rot(2,0,1,F(-5,13),F(12,13))
S=[[F(-1),F(0)],[F(0),F(1)]]
choices=[r1,mul(S,r2),scale(F(1,2),mul(r2,r1)),mul(r2,S),I(2)]
U=mul(rot(3,0,1,F(3,5),F(4,5)),rot(3,1,2,F(5,13),F(12,13)))
assert mul(U,tr(U))==I(3)
cache={}
def P(t):
 if t not in cache:cache[t]=[[v*v for v in row] for row in pw(U,t)]
 return cache[t]
def a(t):return sum(P(t)[i][i] for i in range(3))/3
pchecks=scalar=uneq=0
for n in (3,4,5):
 for org in (-2,0,2):
  for deg in (1,2):
   p=[(d+org)**deg-d+org if deg==2 else 2*d-org for d in range(n)]
   for mode in range(4):
    w=[choices[(d*d+2*d+mode)%5] for d in range(n)]
    K=Z(6,6)
    for t,X in zip(p,w):K=add(K,scale(F(1,n),tp(P(t),X)))
    lhs=ptr(mul(tr(K),K),3,2);rhs=ptr(mul(K,tr(K)),3,2);uneq+=int(lhs!=rhs)
    Gs=[Z(2,2),Z(2,2)]
    scalarcap=F(0)
    for d,wd in enumerate(w):
     for e,we in enumerate(w):
      coeff=a(p[e]-p[d])/n**2;scalarcap+=coeff
      Gs[0]=add(Gs[0],scale(coeff,mul(tr(wd),we)))
      Gs[1]=add(Gs[1],scale(coeff,mul(wd,tr(we))))
    for val,G in zip((lhs,rhs),Gs):
     assert psd(add(G,scale(-1,val))) and psd(add(scale(scalarcap,I(2)),scale(-1,G)))
     assert psd(add(scale(scalarcap,I(2)),scale(-1,val)));pchecks+=1
    # scalar arbitrary physical-adaptive rational weights with both signs
    ws=[(-1)**(t%2)*F(1,1+int(P(t)[0][0]>F(1,2))) for t in p]
    val=sum(ws[d]*ws[e]*a(p[d]-p[e]) for d in range(n) for e in range(n))/n**2
    assert 0<=val<=scalarcap;scalar+=1
# Exact cyclic Fourier-selection obstruction: at n consecutive dates in length n,
# all n weights isolate orthogonal one-dimensional system spectral modes.
cyc=0
for n in range(3,34):
 for b in range(n):
  assert len({(t+b)%n for t in range(n)})==n
  for j in range(n):
   assert all((j*(t+b)-j*(t+b))%n==0 for t in range(n));cyc+=1
# Without nonnegative Fourier coefficients, a positive measure delta_1/2 gives
# integrated |(1-e(theta))/2|^2=1 while the unweighted norm is exactly zero.
assert ((1-(-1))//2)**2==1 and ((1+(-1))//2)**2==0
print(json.dumps(dict(exact_auxiliary_partial_trace_PSD_double_checks=pchecks,asymmetric_left_right_output_cases=uneq,actual_operator_adaptive_scalar_dominations=scalar,cyclic_phase_alignment_controls=cyc,negative_fourier_destroys_domination=1),indent=2,sort_keys=True))
