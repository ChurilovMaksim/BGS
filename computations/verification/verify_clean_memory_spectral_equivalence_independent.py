#!/usr/bin/env python3
"""Independent sparse memory lift and exact two-step clearing with genuine hard mask."""
import itertools as I
from collections import defaultdict
import numpy as np
from scipy.sparse import coo_matrix,csr_matrix,eye
from scipy.linalg import eigvals
def need(k,m):
 if not k:raise RuntimeError(m)
def native(n,seed,innovation):
 rng=np.random.default_rng(seed);pairs=list(I.product(range(n),repeat=2));idx={a:i for i,a in enumerate(pairs)};d=n*n;T=lambda a:((3*a[0]+2*a[1])%n,(4*a[0]+3*a[1])%n)
 A=np.zeros((d,d),complex);phase=np.exp(2j*np.pi*rng.random(d));rad=9 if innovation else 1
 for a,(k,b) in enumerate(pairs):
  p=T((k,b));A[idx[p],a]=phase[a]
  if innovation:
   for dx,dy in [(-1,-1),(-1,1),(1,-1),(1,1),(0,1)]:
    beta=((p[0]+dx)%n,(p[1]+dy)%n);A[idx[beta],a]=.002*(rng.random()+1j*rng.random())
 C=np.tile(np.eye(d),(1,n));dat=[];rows=[];cols=[];rd=[];cd=[];dd=[]
 for beta,alpha in zip(*A.nonzero()):
  b=pairs[alpha][1];l=pairs[beta][1];dd.append(A[beta,alpha]);rd.append(b*d+beta);cd.append(alpha)
  for previous in range(n):
   if min((6*b-previous-l)%n,(previous+l-6*b)%n)>=rad:continue
   dat.append(A[beta,alpha]);rows.append(b*d+beta);cols.append(previous*d+alpha)
 L=coo_matrix((dat,(rows,cols)),shape=(n*d,n*d)).tocsr()
 J=coo_matrix((dd,(rd,cd)),shape=(n*d,d)).tocsr();C=csr_matrix(C)
 ai=np.linalg.inv(A)
 for _ in range(4):
  x=rng.random(d)+1j*rng.random(d);v=rng.random(n*d)+1j*rng.random(n*d)
  need(np.linalg.norm(L@(J@x)-J@(A@x))<1e-10,'two-edge embedded relation')
  need(np.linalg.norm(L@(L@v)-J@(C@(L@v)))<1e-10,'arbitrary old memory relation')
  P=lambda v:J@(ai@(ai@(C@(L@v))))
  need(np.linalg.norm(P(P(v))-P(v))<1e-8,'oblique idempotent')
  need(np.linalg.norm(P(L@v)-L@P(v))<1e-8,'nonreducing')
  need(np.linalg.norm(L@(L@(v-P(v))))<1e-8,'fast degree not two')
 if not innovation:
  P=(J@ai@ai)@C@L
  for eps in (1e-8,1e-10):
   M=L.toarray();bad=rng.standard_normal(M.shape)+1j*rng.standard_normal(M.shape);M=M+eps*bad/np.linalg.norm(bad,2);z=eigvals(M)
   old=eigvals(A);hi=z[abs(z)>.5];lo=z[abs(z)<.5];need(len(hi)==d and len(lo)==(n-1)*d and max(abs(lo))<20*eps**.5,'algebraic split')
   need(max(min(abs(v-old)) for v in hi)<20*eps,'slow spectrum shift')
 return n*d,L.nnz
def main():
 a=[native(n,s,e) for n,s,e in [(3,19,False),(5,30,False),(19,41,True),(21,17,True)]]
 print('PASS independent hard-mask memory intertwining, commuting nonorthogonal projection, exact square-zero complement',a,'; 20 random vector matrix identities per family and four perturbed spectral root-count tests.')
if __name__=='__main__':main()
