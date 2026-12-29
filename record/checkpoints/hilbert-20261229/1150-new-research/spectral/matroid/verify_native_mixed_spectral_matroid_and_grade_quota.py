#!/usr/bin/env python3
"""Finite block ranks, Rado matching, native F41² grade ranks, denominator conductors and toric jets."""
if not __debug__: raise RuntimeError('optimized Python disables verification')
import itertools as I,random,json,sys,importlib.util,pathlib,math
from fractions import Fraction as Q
from collections import defaultdict
rng=random.Random(2220701);P=1000003

def rank(a,p):
 if not a:return 0
 a=[[t%p for t in v] for v in a];s=0
 for j in range(len(a[0])):
  t=next((i for i in range(s,len(a)) if a[i][j]),None)
  if t is None:continue
  a[s],a[t]=a[t],a[s];c=pow(a[s][j],-1,p);a[s]=[(x*c)%p for x in a[s]]
  for i in range(s+1,len(a)):
   v=a[i][j]
   if v:a[i]=[(x-v*y)%p for x,y in zip(a[i],a[s])]
  s+=1
  if s==len(a):break
 return s

# Actual exhaustive native base replay is a dependency, not an independent proof of TRACE826.
path=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else pathlib.Path(__file__).with_name('replay_native_41_late_clock_gaussian_plateau.py');spec=importlib.util.spec_from_file_location('up826',path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);out=m.replay41();assert out['branches']==41 and out['curvature']==21
svals,disc=m.EXPECTED_SPLIT,m.EXPECTED_DISCRIMINANT
Ds={h:{int(pow(z,20,41)==1) for t,z in zip(svals,disc) if t==h} for h in range(1,8)};assert {h for h,z in Ds.items() if len(z)==2}=={1,3,5,6}
Q2=m.EXPECTED_DRIFT_LEAD;drift=[h for h in m.EXPECTED_DRIFT[:20] for _ in range(2)]+[15]
Ds1={h:rank([[u%41,u//41] for u,v in zip(Q2,drift) if v==h],41) for h in set(drift)};assert sum(Ds1.values())==12 and {h for h,z in Ds1.items() if z==2}=={9,10,12,14}
# For s-valued sibling and curvature, each residue differs by an F41× multiple of sqrt(Δ) or its inverse.
real_im_s=0
for s in sorted(Ds):
 root=[next(u for u in range(1681) if m.qmul(u,u)==z) for s0,z in zip(svals,disc) if s0==s]
 for values in (root,[m.qinv(r) for r in root]):
  assert all(u and (u%41==0 or u//41==0) for u in values)
  assert rank([[x%41,x//41] for x in values],41)==len(Ds[s]);real_im_s+=1
assert 1+sum(map(len,Ds.values()))==12
allgrades=set();markers=0;pointgrades=0
for n in range(1,26):
 den=40*41**(n-1);V=[(2,1)]+[(s+2,len(Ds[s])) for s in Ds]
 for j in range(1,n):
  a=41**j;V += [(a+1+h,t) for h,t in Ds1.items()]+[(2*a-s,len(Ds[s])) for s in Ds]
  for digit in (1,2,7,14,20):
   x,y,z=0,digit,2*digit;W=(Q(1,(x-y)*(x-z)),Q(1,(y-x)*(y-z)),Q(1,(z-x)*(z-y)));assert sum(W)==sum(w*i for w,i in zip(W,(x,y,z)))==0 and sum(w*i*i for w,i in zip(W,(x,y,z)))==1;markers+=1
 assert len(set(q for q,r in V))==8+15*(n-1) and sum(r for q,r in V)==23*n-11
 for q,r in V:
  a=Q(q,den);assert 0<a<1 and q%41 and a not in allgrades;v=a.denominator;l=0
  while v%41==0:l+=1;v//=41
  assert l==n-1;allgrades.add(a);pointgrades+=r
 assert 180%41!=0 and 200%41!=0
# Exact independent guarded field rank vs block Hall predictions on every labelled sublist.
models=choices=deficits=0
for supports in (({0,1},{0,1},{2,3}),({0,1},{1,2},{2,3}),({0,1,2},{1,2},{0,3}),({0,1},{0,1,2},{2,3},{1,3}),({0,1,3},{1,2},{2,4}),({0},{0,1},{0,2},{1,2})):
 n=1+max(set.union(*supports));S=len(supports);labs=[d for d,B in enumerate(supports) for _ in range(max(2,len(B)+1))];xx=[[rng.randrange(1,P) if j in supports[d] else 0 for j in range(n)] for d in labs];N=len(xx); full={k:rank([v for d,v in zip(labs,xx) if k>>d&1],P) for k in range(1<<S)}
 assert all(full[k]==len(set().union(*(B for d,B in enumerate(supports) if k>>d&1))) for k in full)
 for mask in range(1<<N):
  J=[j for j in range(N) if mask>>j&1];K=[sum(labs[j]==d for j in J) for d in range(S)];obs=rank([xx[j] for j in J],P);pred=min(full[k]+sum(t for d,t in enumerate(K) if not k>>d&1) for k in full);assert obs==pred;choices+=1
  if all(t<=len(B) for t,B in zip(K,supports)) and obs<len(J):deficits+=1
 models+=1
assert deficits>0
# Distinguished-block symmetry is necessary: a representable nonsymmetric dataset of overall rank two.
assert rank([[1,0],[2,0],[0,1]],101)==2 and rank([[1,0],[2,0]],101)==1
# Direct largest independent transversal for free ground vs deficiency; duplicates and empty candidates allowed.
rad=0
for h in range(1,8):
 for _ in range(80):
  sets=[{k for k in range(5) if rng.getrandbits(1)} for j in range(h)]
  poss={0};
  for B in sets:poss|={x|(1<<b) for x in poss for b in B if not x>>b&1}
  best=max(x.bit_count() for x in poss);delta=max(mask.bit_count()-len(set().union(*(B for j,B in enumerate(sets) if mask>>j&1))) for mask in range(1<<h));assert h-delta==best;rad+=1
# Generic real slope: compare the full permutation determinant with the leading grouped Vandermonde.
from math import prod
ct=toric=0
for dim in (2,3,5):
 for _ in range(12):
  V=[]
  while len(V)<3:
   a=tuple(rng.randrange(-3,4) for j in range(dim))
   if a not in V:V.append(a)
  ell=next(j for j in range(1,300) if len({sum(v*k**i for i,v in enumerate(y)) for y in V for k in [j]})==3);w=[sum(v*ell**i for i,v in enumerate(y)) for y in V]
  nodes=[(q,p) for q,r in enumerate((2,1,2)) for p in range(r)];times=(-4,-1,0,2,7);coef=defaultdict(int)
  for perm in I.permutations(range(5)):
   sig=(-1)**sum(a>b for t,a in enumerate(perm) for b in perm[t+1:]);s=sum(w[q]*times[j] for (q,p),j in zip(nodes,perm));coef[s]+=sig*prod(times[j]**p for (q,p),j in zip(nodes,perm))
  assert coef[max(coef)]!=0;ct+=1
  for e in I.product(range(3),repeat=3):
   lhs=tuple(sum(a*v[i] for a,v in zip(e,V)) for i in range(dim));assert sum(q*ell**i for i,q in enumerate(lhs))==sum(a*b for a,b in zip(e,w));toric+=1
print(json.dumps(dict(status='PASS',native_41_branches_and_curvatures=out['branches']+out['curvature'],native_residue_sibling_curvature_ranks=real_im_s,native_first_grade_ranks=Ds1,graded_initial_forms=pointgrades,distinct_fractional_conductors=len(allgrades),exact_second_divided_difference_weights=markers,block_models=models,all_labelled_sublists=choices,proper_Hall_obstructions=deficits,transversal_deficiency_tests=rad,toric_exponent_controls=toric,weighted_confluent_leads=ct),sort_keys=True))
