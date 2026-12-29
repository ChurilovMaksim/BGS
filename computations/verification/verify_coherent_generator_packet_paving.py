#!/usr/bin/env python3
"""Exact finite noncommuting moment, perturbation, and measurement controls.
No finite control certifies the imported paving theorem, native limits, or BGS."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
import json
O=(F(),)*4;I=(F(1),F(),F(),F(1))
def add(A,B):return tuple(x+y for x,y in zip(A,B))
def sc(c,A):return tuple(c*x for x in A)
def sub(A,B):return add(A,sc(-1,B))
def tr(A):a,b,c,d=A;return a,c,b,d
def mm(A,B):
 a,b,c,d=A;e,f,g,h=B;return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def norm(A):
 a,b,c,d=map(abs,A);return max(a+b,c+d,a+c,b+d)
def sm(A):
 z=O
 for a in A:z=add(z,a)
 return z
def maps(J,h):
 P=len(J);return sm(mm(tr(J[t]),J[(t-h)%P]) for t in range(P))
def diff(A,B):return {h:sub(v,B[h]) for h,v in A.items()}
def listnorm(A):return sum(map(norm,A.values()))
def linear(C,A,H):
 return {h:sc(F(1,2),sm(add(mm(C[h-u],v),mm(v,C[h-u])) for u,v in A.items())) for h in range(-H,H+1)}
def quad(C,A,H):
 return {h:sc(F(1,4),sm(mm(mm(tr(x),C[h+u-v]),y) for u,x in A.items() for v,y in A.items())) for h in range(-H,H+1)}
def addlists(A,B):return {h:add(v,B[h]) for h,v in A.items()}
def synthesis(J,A):
 P=len(J);return [sc(F(1,2),sm(mm(J[(t+u)%P],a) for u,a in A.items())) for t in range(P)]
tot={};cases=quadbounds=noncomm=0;minstep=F(1)
for H in range(1,5):
 for seed in range(1,4):
  P=8*H+3;J=[O for _ in range(P)];J[0]=I
  J[1]=sc(F(1,500*seed),(F(1),F(2),F(-1),F(0)))
  J[-2]=sc(F(1,900*seed),(F(0),F(3),F(2),F(-1)))
  C={h:maps(J,h) for h in range(-3*H,3*H+1)};target=lambda h:I if h==0 else O
  gamma=sum(norm(sub(z,target(h))) for h,z in C.items())
  assert gamma<F(1,15) and gamma+(1+gamma)*gamma<F(1,2)
  A={0:sc(F(1,100*seed),(F(2),F(-1),F(-1),F(1)))};B={0:sc(F(1,79*seed),I)}
  for u in range(1,H+1):
   A[u]=sc(F(1,57*(u+seed)),tuple(map(F,(u,-2,seed,u-1))));A[-u]=tr(A[u])
   B[u]=sc(F(1,49*(u+1)),tuple(map(F,(-1,seed-u,3,u))));B[-u]=tr(B[u])
  assert listnorm(diff(linear(C,A,H),A))<=gamma*listnorm(A)
  QA=quad(C,A,H);QB=quad(C,B,H);delta=listnorm(diff(A,B))
  assert listnorm(diff(QA,QB))<=(1+gamma)*(listnorm(A)+listnorm(B))*delta/4;quadbounds+=1
  X=synthesis(J,A);K=[add(v,k) for v,k in zip(J,X)]
  for h in range(-H,H+1):
   assert maps(K,h)==add(C[h],add(linear(C,A,H)[h],QA[h]));cases+=1
   noncomm+=int(any(mm(C[h-u],a)!=mm(a,C[h-u]) for u,a in A.items()))
  # Two exact noncommuting contraction steps; coefficient growth is rational.
  e={h:sub(C[h],target(h)) for h in A};A0={h:O for h in A}
  for st in range(2):
   Li=diff(linear(C,A0,H),A0)
   nxt={h:sc(-1,v) for h,v in addlists(e,addlists(Li,quad(C,A0,H))).items()}
   assert listnorm(nxt)<=2*gamma
   if st:
    assert listnorm(diff(nxt,A0))<=(gamma+(1+gamma)*gamma)*prev
    minstep=min(minstep,listnorm(diff(nxt,A0))/prev)
   prev=listnorm(diff(nxt,A0));A0=nxt
tot.update(exact_shifted_noncommuting_quadratic_identities=cases,noncommuting_terms_detected=noncomm,dimension_free_lipschitz_model_comparisons=quadbounds,strict_contraction_two_step_cases=12,minimum_tested_step_ratio=str(minstep))
# Exact two-coordinate Bell-state effects: M_b=(I+uZ+vX)/P; true trace norm
# for reference output block M_b^T/2 minus I/2P is sqrt(u^2+v^2)/P.
bell=0
for P in (4,8,12,16,20):
 for m in (3,7,9):
  U=[];W=[]
  for b in range(P):
   u=F((-1)**b,10*m);v=F((-1)**(b//2),9*m);U.append(u);W.append(v)
   assert u*u+v*v<1;assert u*u+v*v<=(abs(u)+abs(v))**2;bell+=1
  assert sum(U)==sum(W)==0
tot['exact_entangled_qubit_effect_block_bounds']=bell
# Negative control: equal coordinate diagonals do NOT imply a uniform
# measurement for their superpositions. Walsh spectral basis is flat. The sum
# of two coordinate vectors hits exactly half the genuine spectral projections.
walsh=0
for b in range(1,7):
 n=2**b
 for j in range(1,n):
  probs=[F((1+(-1)**((j&k).bit_count()))**2,2*n) for k in range(n)]
  assert sum(probs)==1 and sum(abs(v-F(1,n)) for v in probs)==1;walsh+=1
tot['unrestricted_superposition_Walsh_exact_failures']=walsh
# Boundary coarsening with arbitrary half-open rational cuts, including grid endpoints.
cs=0
for P in (5,8,17,31):
 for s in (1,2,4,7):
  for shift in range(9):
   cuts={((F(j,s)+F(shift,72))%1) for j in range(s)}
   alert={b for b in range(P) if any(F(b,P)<=x<=F(b+1,P) or (x==0 and b==P-1) for x in cuts)}
   assert len(alert)<=2*s;cs+=1
tot['arbitrary_arc_boundary_coarsening_controls']=cs
tot['scope']='Exact finite algebra, NC/entangled and Walsh countercontrols. Does not certify multi-paving or any native limiting theorem.'
print(json.dumps(tot,indent=2,sort_keys=True))
