if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from itertools import product
import json,math

def calc():
 weights=degree=norm=outer=0
 for N in list(range(41,443,2))+[41**2]:
  J=N*(N-1);D=N//8;assert 17*N**5<=2**N and (D+1)**2<=2**N and Q(N*N,4)+N<=J and 2*J+1<=2*N*N
  for m in range(1,2*N+1):
   x=Q(m,N);w=16*max(Q(0),1-4*abs(x-Q(3,2)))**2;c=16*(N-2*abs(2*m-3*N))**2 if Q(5*N,4)<m<Q(7*N,4) else 0;assert N**4*w/N**2==c
   if m<N:assert N**4*Q(2,N**2)*(1-Q(m,N))==2*N*(N-m)
   weights+=1
   if w:assert m<=Q(7*N,4);outer+=1
  for d in range(1,D+1):
   assert Q(7*N,2)*d<=J;degree+=1
   assert (d+1)**2*2**(N*N//8)*(17*N**5)**d<=2**J;norm+=1
 return weights,degree,norm,outer

def smaltorus():
 # 2x2 rational orthogonal scatter. Test inverse=unitary-adjoint-on-torus, and explicit Laurent integrality.
 from collections import defaultdict
 def mult(a,b):
  c=defaultdict(Q)
  for i,x in a.items():
   for j,y in b.items():c[i+j]+=x*y
  return {i:x for i,x in c.items()if x}
 def mm(A,B):
  def entry(i,j):
   c=defaultdict(Q)
   for k in range(2):
    for key,v in mult(A[i][k],B[k][j]).items():c[key]+=v
   return {i:x for i,x in c.items()if x}
  return [[entry(i,j) for j in range(2)]for i in range(2)]
 def tr(A):
  c=defaultdict(Q)
  for i in range(2):
   for j,x in A[i][i].items():c[j]+=x
  return c
 tests=rogue=0;I=[[{0:Q(1)},{}],[{},{0:Q(1)}]]
 for fr in (Q(1,2),Q(1,3),Q(2,5)):
  a=(1-fr**2)/(1+fr**2);b=2*fr/(1+fr**2);K=math.lcm(a.denominator,b.denominator)
  U=[[{1:a},{1:b}],[{-1:-b},{-1:a}]];V=[[{-1:a},{1:-b}],[{-1:b},{1:a}]];assert mm(U,V)==I;F=G=I
  for m in range(1,13):
   F=mm(F,U);G=mm(G,V);f=mult(tr(F),tr(G));assert all(abs(i)<=2*m and (x*K**(2*m)).denominator==1 for i,x in f.items());tests+=len(f)
   rogue+=any((x*K**m).denominator>1 for x in f.values())
 return tests,rogue
print(json.dumps(dict(growing_N_weight_degree_height_budgets=calc(),direct_full_inverse_Laurent_ledger_and_missing_factor_counterexamples=smaltorus(),scope='Actual sampled weights and uniform model budget; the microscopic pin is not numerically resolved by the effective floor.'),sort_keys=True))
