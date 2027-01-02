import json, math, numpy as np
# Small exact grids via rational arithmetic for Q_t phases.
from fractions import Fraction as F

def sm(A,B):return [[sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
def power(t):
 A=[[1,0],[0,1]]; S=[[3,4],[2,3]]
 for _ in range(t): A=sm(A,S)
 return A

def inv(A):
 a,b=A[0];c,d=A[1];det=a*d-b*c
 return [[F(d,det),F(-b,det)],[F(-c,det),F(a,det)]]
def matvec(A,v):return tuple(sum(row[j]*v[j] for j in range(2)) for row in A)
def frac(x):return x%1

def grid(t):
 S=power(t);A=[[S[0][0]-1,S[0][1]],[S[1][0],S[1][1]-1]]; I=inv(A);D=abs(A[0][0]*A[1][1]-A[0][1]*A[1][0]); dic={}
 for i in range(D):
  for j in range(D):
   x=tuple(map(frac,matvec(I,(i,j))))
   dic.setdefault(x,(i,j))
   if len(dic)==D:break
  if len(dic)==D:break
 return dic,I,D

def phase(I,n):
 a=matvec(I,n); q=(a[0]*n[1]-a[1]*n[0]-n[0]*n[1])/2
 return frac(q)
checks=0;worst=0
# t=1,2,3 quotient sizes moderate. Verify phase polarization by exact rational check on actual Q_t;
# full pullback m=2t may be large, so exact factor identity separately.
for t in range(1,4):
 dic,I,D=grid(t);S2=power(2*t);D2=abs((S2[0][0]-1)*(S2[1][1]-1)-S2[0][1]*S2[1][0]);b=power(t)[1][0]
 if D2!=8*b*b or D2%D:raise RuntimeError('factor')
 vals={x:phase(I,n) for x,n in dic.items()}
 for x,n in dic.items():
  if phase(I,matvec([[3,4],[2,3]],n))!=vals[x]:raise RuntimeError('cyclic')
 for h,hn in dic.items():
  c=0j
  for x,xn in dic.items():
   xx=tuple(frac(a+b) for a,b in zip(x,h))
   delta=frac(vals[xx]-vals[x]); theory=frac(vals[h]+x[0]*hn[1]-x[1]*hn[0]);
   if delta!=theory: raise RuntimeError(('polar',t,x,h,delta,theory))
   c+=np.exp(2j*np.pi*float(delta))/D
  target=1 if h==(0,0) else 0
  worst=max(worst,abs(c-target))
  if abs(c-target)>1e-10:raise RuntimeError('correlation')
  checks+=1
print(json.dumps({'exact_quotient_correlation_shifts':checks,'max_numeric_residual':worst,'clocks':[2,4,6]},sort_keys=True))
