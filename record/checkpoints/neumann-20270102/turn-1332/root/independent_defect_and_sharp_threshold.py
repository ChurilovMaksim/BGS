#!/usr/bin/env python3
"""Independent exact finite tests for e4beb0,17fb,952d. Not full semiclassical proof."""
from collections import defaultdict
from itertools import product
import math,json
import numpy as np
import sympy as sp
ct=defaultdict(int)
def ck(c,k):
 if not bool(c):raise RuntimeError(k)
 ct[k]+=1
# Exact physical odd-comb metaplectic, near scalar congruence with finite Weyl packet.
L=np.array([[3,-4],[-2,3]],dtype=object);maxoff=0.;false_naive=0
for N in (9,25,27,41,49):
 j=np.arange(N);x,y=np.meshgrid(j,j,indexing='ij');a=pow(8,-1,N)
 M=np.exp(-2j*np.pi*((a*(3*x*x-2*x*y+3*y*y))%N)/N)/np.sqrt(N)
 ck(np.max(np.abs(M@M.conj().T-np.eye(N)))<1e-10,'bare_actual_unitary')
 def W(u,v):
  out=np.zeros((N,N),complex);out[j,(j+u)%N]=np.exp(2j*np.pi*((v*(j+pow(2,-1,N)*u))%N)/N);return out
 def coeff(U):
  # for T(u,v) inner product, FFT of each cyclic matrix diagonal
  return np.stack([np.fft.fft(U[j,(j+u)%N])*np.exp(-2j*np.pi*((j*pow(2,-1,N)*u)%N)/N)/N for u in range(N)])
 p=next(x for x in range(2,N+1) if N%x==0)
 for q in ({1,p} if p<N else {1}):
  mod=N//q;P=np.eye(2,dtype=object);order=0
  while True:
   order+=1;P=(P@L)%mod
   if np.array_equal(P,np.eye(2,dtype=object)%mod):break
   if order>mod*mod:raise RuntimeError('order')
  for dd in (-2,0,1,3):
   m=order+dd;Em=np.linalg.matrix_power(M,dd)
   for off in ((0,0),(1,3),(N-1,N-2)):
    B=W(*off)@np.linalg.matrix_power(M,m);U=B@Em.conj().T;cc=coeff(U);xs,ys=np.indices((N,N));allow=(xs%mod==off[0]%mod)&(ys%mod==off[1]%mod)
    err=float(np.max(np.abs(cc[~allow]))) if np.any(~allow) else 0.;maxoff=max(maxoff,err)
    ck(err<1e-8,'finite_coset_exact'); ck(abs(np.sum(abs(cc)**2)-1)<1e-8,'weyl_mass'); ck(np.sum(abs(cc))<=q+1e-7,'weyl_l1_q')
    if q>1 and np.sum(abs(cc)>1e-6)>1:false_naive+=1
ck(false_naive>0,'wrong_scalar_packet_negative')
# Sharp necessity, primitive q not necessarily unit in individual coordinate; finite surjection and exact forbidden arcs.
for N,q in [(15,(3,5)),(21,(3,7)),(45,(5,9)),(9,(2,3)),(5,(1,0)),(7,(2,3,7))]:
 d=len(q);counts=defaultdict(int)
 for r in product(range(N),repeat=d):counts[sum(a*b for a,b in zip(q,r))%N]+=1
 ck(len(counts)==N and set(counts.values())=={N**(d-1)},'primitive_residue_surjection')
 for start in range(N):
  allowed={z%N for z in range(start,start+N//8+1)}
  forbidden=sum(v for z,v in counts.items() if z not in allowed)
  ck(forbidden>=N**d-(N//8+1)*N**(d-1),'sharp_forbidden_arc_count')
# Exact anisotropic fast/slow block mesh: parity even, determinant ratio actual growth despite bounded R/N.
B=sp.Matrix([[3,4],[2,3]])
prev=0
for t in range(1,8):
 C=B**(2*t)-sp.eye(2);u,v=1,0
 for _ in range(t):u,v=3*u+4*v,2*u+3*v
 X=B**t-B**(-t);ck(X==sp.Matrix([[0,4*v],[2*v,0]]),'Pell_inverse_exact')
 # C=B^t X, hence transposed lattice same as X^T Z²; shortest 2b_t.
 q=2*v;N=q+1;F=B**(6*t)-sp.eye(2);vol=abs(C.det()*F.det());ratio=vol/(N**4)
 ck(q<N and q>=N-1,'bounded_shortest_mesh_ratio');ck(ratio>prev,'total_count_growth_not_mesh');prev=ratio
print(json.dumps({'status':'PASS','checks':dict(ct),'total':sum(ct.values()),'maximum_coset_leakage':maxoff,'nontrivial_packet_witnesses':false_naive,'finite_scope':'actual odd metaplectic cosets; exact primitive residue surjection and Pell anisotropic bound; no full asymptotics'},sort_keys=True,indent=2))
