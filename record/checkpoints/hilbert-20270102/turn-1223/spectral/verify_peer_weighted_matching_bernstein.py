"""Referee controls checked on exact Fourier projection grid configurations."""
import numpy as np
import itertools as I, math, json, random
g=np.random.default_rng(20270102); rng=random.Random(9217)
grids=positive=negative=signed=colors=0
for L in (7,9,11,13):
 for n in (2,3,4):
  sites=np.array(list(I.combinations(range(L),n)))
  roots=np.exp(2j*np.pi*np.arange(L)/L)
  p=np.array([np.prod([abs(roots[i]-roots[j])**2 for i,j in I.combinations(a,2)])/L**n for a in sites])
  assert abs(p.sum()-1)<2e-12;grids+=1
  for cells in (3,4):
   cell=lambda i: min(cells-1,i*cells//L)
   # Two disjoint spatial functions depend on exact positions, not just counts.
   def YY(a,S):
    inside=[x for x in a if cell(x) in S]
    return sum(1+((x+1)*(y+2)%L)/L for x in inside for y in inside)/10
   H=np.array([[YY(a,{0,1}),YY(a,set(range(2,cells)))] for a in sites])
   for u in (-2,-.8,-.25,.25,.8,2):
    prod=np.exp(u*H[:,0])@p *(np.exp(u*H[:,1])@p)
    assert np.exp(u*H.sum(axis=1))@p<=prod+3e-7*prod
    if u<0:negative+=1
    else: positive+=1
   # Direct signed original kernel with loops; verify full configuration mean against det corrs.
   K=np.cos(2*np.pi*np.multiply.outer(np.arange(L),np.arange(L))/L)
   full=np.array([K[np.ix_(a,a)].sum() for a in sites])
   P=np.array([[sum((roots[i]/roots[j])**s for s in range(n))/L for j in range(L)] for i in range(L)])
   mu=n/L*np.trace(K)+sum(K[i,j]*((n/L)**2-abs(P[i,j])**2) for i in range(L) for j in range(L) if i!=j)
   assert abs(full@p-mu)<2e-11
   for u in (-.02,-.01,.01,.02):
    # Finite bound using the actual finite sup e.g. Hoeffding; not proposed as uniform proof.
    assert 0<np.log(np.exp(u*(full-mu))@p)<=u**2*(full.max()-full.min())**2/8+1e-12
    signed+=1
for vertices in range(1,21):
 for seed in range(16):
  E=[]
  for i in range(vertices):
   for j in range(i,vertices):
    E.extend([(i,j)]*rng.randrange(4))
  rng.shuffle(E);degree=max((sum(v in e for e in E) for v in range(vertices)),default=0);by=[]
  for u,v in E:
   A=next((A for A in by if u not in A and v not in A),None)
   if A is None:A=set();by.append(A)
   A.update((u,v))
  assert len(by)<=2*degree;colors+=1
print(json.dumps(dict(genuine_Fourier_projection_grids=grids,
 position_sensitive_disjoint_increasing_NA_checks=positive,position_sensitive_disjoint_decreasing_NA_checks=negative,
 full_signed_loop_log_MGF_checks=signed,weighted_parallel_edge_matchings_including_loops=colors),indent=2))
