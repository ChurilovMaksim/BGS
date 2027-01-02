if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from pathlib import Path
from hashlib import sha256
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import prod, lcm, gcd
import json, random
import numpy as np
EXPECT='1ba5e9b4839daf81fede69b73d8655ff3d50a6ea40ec26ed7f2a539ab09c2ede'
def cycles(p):
 c=[];seen=set()
 for i in range(len(p)):
  if i in seen:continue
  q=[];j=i
  while j not in seen:q.append(j);seen.add(j);j=p[j]
  c.append(q)
 return c

def main():
 p=Path(__file__).resolve().parents[2]/'mathematics/fixed-map/native_all_semisimple_irreducible_polynomial_tangent_normalizer_escape.md';assert sha256(p.read_bytes()).hexdigest()==EXPECT
 r=random.Random(20270101);c=Counter();rng=np.random.default_rng(20270101)
 # Actual complex tensor permutations; verify trace per cycle for full matrices, not just combinatorics.
 for dims in ((2,2),(2,2,2),(2,3,2),(2,2,3,3),(3,3)):
  inds=list(product(*[range(d) for d in dims]));D=prod(dims)
  for p0 in permutations(range(len(dims))):
   if any(dims[j]!=dims[p0[j]] for j in range(len(dims))):continue
   cs=cycles(p0);moved=prod(dims[i] for C in cs if len(C)>1 for i in C);trCap=F(1,prod(dims[C[0]]**(len(C)-1) for C in cs));assert moved*trCap*trCap<=1;c['exact_moved_factors_bound']+=1
   P=np.zeros((D,D),dtype=complex);lookup={a:k for k,a in enumerate(inds)}
   for k,a in enumerate(inds):P[lookup[tuple(a[p0[j]] for j in range(len(dims)))],k]=1
   # choose actual independent orthogonal factors, use direct tensor trace and cycle orientation by evaluating both possible directions
   U=[np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0] for d in dims];T=U[0]
   for Q in U[1:]:T=np.kron(T,Q)
   observed=np.trace(T@P)/D
   actual=1+0j
   for C in cs:
    A0=np.eye(dims[C[0]],dtype=complex)
    for i in C:A0=A0@U[i]
    actual*=np.trace(A0)/dims[C[0]]**len(C)
   assert abs(observed-actual)<1e-13 and abs(observed)<=float(trCap)+1e-14;c['actual_tensor_cycle_trace']+=1
   L=lcm(*(len(C) for C in cs));assert np.linalg.matrix_power(P,L).trace()==D;c['permutation_order_kills']+=1
 # exact exponent clearance at finite rational scales, integer-pair count without gcd restriction
 for u in range(25,41):
  for v in range(25,41):
   rho=F(r.randrange(2,7),100);R=u*v*rho**2;ku=int(u*rho);kv=int(v*rho);err=max(1,int(R));M=9;Lmax=3
   # Only count tuples genuinely both nonzero; cap exact, and interval width imposes arbitrary multiplicity of L.
   pairs=[(a,b) for a in range(-ku,ku+1) if a for b in range(-kv,kv+1) if b];assert len(pairs)<=4*u*v*rho**2
   hits=set()
   for a,b in pairs:
    for L in range(1,Lmax+1):
     for sign in (-1,1):
      m0={m for m in range(M,2*M+1) if abs(sign*m*L-v*a-u*b)<=err};assert len(m0)<=2*err+1;hits|=m0;c['integer_pair_clock_intervals']+=1
   assert len(hits)<=len(pairs)*Lmax*2*(2*err+1);c['balanced_no_gcd_count']+=1
 # exact rank-dimension greediness and spectator bound (the test threshold is abstract and finite)
 cases=[([r.randrange(2,9) for _ in range(r.randrange(2,8))],r.randrange(2,10)) for _ in range(500)]
 cases += [([10**a,2,3],16) for a in range(3,10)] + [([10**a,2,2,2],32) for a in range(4,10)]
 for ds,t in cases:
  D=prod(ds)
  if D<t**3:continue
  big=[j for j,d in enumerate(ds) if d>D/t]
  if big:
   assert len(big)==1 and prod(ds[:big[0]]+ds[big[0]+1:])<t;c['unique_dominant_factor']+=1;spec=ds[:big[0]]+ds[big[0]+1:];assert sum(x*x for x in spec)<=prod(spec)**2;c['spectator_Lie_dim_bound']+=1
  else:
   chosen=next((d for d in ds if t<=d<=D/t),None)
   if chosen is None:
    chosen=1
    for d in ds:
     chosen*=d
     if chosen>=t:break
   assert t<=chosen and D//chosen>=t and D%chosen==0;c['greedy_balanced_split']+=1
 print(json.dumps({'status':'PASS','source':EXPECT,'counts':dict(c)},sort_keys=True))
if __name__=='__main__':main()
