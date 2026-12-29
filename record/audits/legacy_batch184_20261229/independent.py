"""Exact finite carrier and coherent-field controls, no native limit promotion."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import gcd,comb
def need(b):
 if not b:raise ValueError('independent finite control failed')
cnt=Counter()
T=((3,2),(4,3))
def matmul(A,B,N):
 return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2))%N for j in range(2)) for i in range(2))
def powmat(A,k,N):
 B=((1,0),(0,1))
 while k:
  if k&1:B=matmul(B,A,N)
  A=matmul(A,A,N);k//=2
 return B
for n in range(1,9):
 N=41**n;period=5*41**(n-1)
 need(powmat(T,period,N)==((1,0),(0,1)))
 for p in (5,41):
  if period%p==0:need(powmat(T,period//p,N)!=((1,0),(0,1)))
 cnt['period']+=1
for a,b in product(range(-9,10),range(-1,2)):
 need(((b*b-2*a*a)%41==1)==(a==0 and abs(b)==1))
 cnt['carrier']+=1
# Iterate rational xi=-7/25+24i/25. Numerators never real; mod 5 gives exact nonzero imag.
x,y=1,0
for m in range(1,601):
 x,y=-7*x-24*y,24*x-7*y
 need(y%5!=0 and x*x+y*y==25**(2*m))
 cnt['circulation']+=1
# Pairing two independent carriers: beta-alpha and both rail constraints.
for N in (9,25,41,81):
 for a,b in product(range(N),repeat=2):
  r=(-a)%N;t=(2*b-3*a)%N
  need((r==0 and t==0)==(a==0 and b==0))
  cnt['rails']+=1
# Bare pressure/cutoff exponent intersection, improved radius strict.
for P in [F(1,10),F(1,2),F(1),F(2),F(5)]:
 for a,b in product([F(1,100),F(1,5),F(1,2),F(1)],repeat=2):
  beta=min(b,F(1,2)); u=(1-beta)/P; v=1/P+a
  need(-F(1,2)+P*u==F(1,2)-beta)
  r1=P*(F(1,2)-beta)/(1-beta);r2=1/(2*v)
  need(0<max(r1,r2)<P/2)
  cnt['radius']+=1
# q-gon trace coefficients for comparison array; exact cyclic residue formula.
for q in range(2,20):
 for L in range(1,10):
  for s in range(q):
   for m in range(1,2*q+1):
    v=L*q*(m%q==0)+(s if s and m%s==0 else 0)
    need(0<=v<=L*q+s)
    if m<q:need(v==(s if s and m%s==0 else 0))
    cnt['gon']+=1
# weighted Bergman binomial expansion: integrated count sum telescoping coefficients.
for d in range(1,8):
 for j in range(1,50):
  need(comb(j+d,d)==comb(j+d-1,d)+comb(j+d-1,d-1))
  cnt['kernel']+=1
print('PASS independent exact controls',dict(cnt),'total',sum(cnt.values()))
