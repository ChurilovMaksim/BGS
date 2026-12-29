#!/usr/bin/env python3
"""Finite exact strict-alternant and unitary time-register defect controls.
No imaginary-time asymptotic or transcendendence is certified by numbers.
"""
if not __debug__:raise RuntimeError('optimized Python prohibited')
import itertools as it,json,sys,random
from math import comb
C={}
def ck(t,k):
 if not t:raise AssertionError(k)
 C[k]=C.get(k,0)+1
rng=random.Random(92043)
for n in range(2,7):
 for _ in range(25):
  a=sorted(rng.sample(range(-30,31),n),reverse=True);lam=sorted([rng.randrange(-5,9) for j in range(n)],reverse=True)
  for c in ([lam[j]+n-1-j for j in range(n)],[n-1-j for j in range(n)]):
   top=sum(x*y for x,y in zip(a,c));identity=tuple(range(n));ck(sum(a[i]*c[i] for i in range(n))==top,'exact_identity_scale')
   for perm in it.permutations(range(n)):
    if perm!=identity:ck(sum(a[i]*c[perm[i]] for i in range(n))<top,'strict_alternant_leading_permutation')
# Dominance support via exact transfer from a partition.
for n in range(2,8):
 for _ in range(60):
  mu=sorted([rng.randrange(-6,10) for j in range(n)],reverse=True);a=sorted(rng.sample(range(-30,31),n),reverse=True)
  l=mu.copy();i,j=sorted(rng.sample(range(n),2));l[i]+=1;l[j]-=1;l.sort(reverse=True)
  pref=[sum(l[:k])-sum(mu[:k]) for k in range(1,n)];ck(all(v>=0 for v in pref) and sum(l)==sum(mu),'exact_dominance_transfer');ck(sum(x*(u-v) for x,u,v in zip(a,l,mu))==sum((a[k]-a[k+1])*pref[k] for k in range(n-1))>0,'summation_by_parts_strict')
# Signed permutation unitary with exact forward register and arbitrary signed
# permutation boundary on Wlast + residual -> W0 + residual.
def mul(A,B):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)]for row in A]
def trace(A):return sum(A[i][i] for i in range(len(A)))
def traces(A,P):
 if not A:return [0]*P
 X=[[int(i==j) for j in range(len(A))] for i in range(len(A))];a=[]
 for _ in range(P):X=mul(X,A);a.append(trace(X))
 return a
def newton(p):
 e=[1]
 for j in range(1,len(p)+1):
  z=sum((-1)**(m-1)*e[j-m]*p[m-1] for m in range(1,j+1));ck(z%j==0,'integral_Newton');e.append(z//j)
 return e
for P,r,D in it.product(range(2,7),(1,2),range(0,6)):
 N=P*r+D
 for _ in range(12):
  A=[[0]*N for i in range(N)];left=list(range((P-1)*r,P*r+D));right=list(range(r))+list(range(P*r,N));rng.shuffle(right)
  for j in range((P-1)*r):A[j+r][j]=1
  for i,j in zip(left,right):A[j][i]=rng.choice((-1,1))
  R=[row[P*r:] for row in A[P*r:]];pa,pb=traces(A,P-1),traces(R,P-1);ck(pa==pb,'exact_residual_trace_budget')
  ea,eb=newton(pa),newton(pb);ck(ea==eb,'exact_residual_Newton_coefficients');
  if D<P-1:ck(ea[D+1]==0,'forced_secular_zero_short_defect')
# Comparator determinant (1-z^P)^r (1-z)^(P-1): unique coefficient for each j.
for P,r in it.product(range(2,20),range(1,11)):
 N=P*r+P-1;pol=[0]*(N+1)
 for k in range(r+1):
  for l in range(P):pol[k*P+l]+=(-1)**(k+l)*comb(r,k)*comb(P-1,l)
 ck(all(pol),'sharp_nonzero_all_coefficients_comparator')
# Wrong claim that trace equality persists at P: pure cyclic register has
# Tr V^P = P, D=0; exactly at the boundary it fails.
for P in range(2,12):
 A=[[int(i==(j+1)%P) for j in range(P)]for i in range(P)];ck(traces(A,P)[-1]==P,'negative_P_boundary')
if '--negative-control' in sys.argv:ck(False,'deliberate_wrong_nonvanishing')
print(json.dumps({'status':'PASS','scope':'exact finite alternants, integer matrix powers and characteristic coefficients','counts':C},sort_keys=True))
