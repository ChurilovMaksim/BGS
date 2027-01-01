#!/usr/bin/env python3
"""Independent finite block-quadrature coefficient check; not the native geometry theorem."""
if not __debug__:
 raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import os
for k in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):os.environ[k]='1'
import numpy as np
from itertools import product
from math import ceil
import json

def Fflat(D,M,p,alpha):
 # Gauss-Legendre on each kept hard-cell interval, one block per cell.
 node,w=np.polynomial.legendre.leggauss(p)
 x=(np.arange(M)[:,None]+.5)/M-.5+alpha*node[None,:]/(2*M)
 wt=np.tile(alpha*w/(2*M),M);x=x.ravel();n=M*p
 return np.sqrt(D*wt[:,None]*wt[None,:])*np.exp(-2j*np.pi*D*x[:,None]*x[None,:])
def coeff(F,M,p):
 n=len(F);d=2*n
 A=[np.zeros((d,d),complex) for _ in range(7)];A[0]=np.eye(d,dtype=complex)
 edges=[0.]*4
 for i,j in product(range(M),repeat=2):
  a=slice(i*p,(i+1)*p);b=slice(j*p,(j+1)*p);d0=slice(n+i*p,n+(i+1)*p);d1=slice(n+j*p,n+(j+1)*p)
  U=F[a,b];g=U.conj().T@U;h=U@U.conj().T
  gp=np.eye(p, dtype=complex);hp=gp.copy()
  for k in range(3):
   off=U@gp
   A[2*k+1][a,d1]-=off; A[2*k+1][d1,a]-=off.conj().T
   gp=gp@g;hp=hp@h
   A[2*k+2][a,a]+=hp;A[2*k+2][d1,d1]+=gp
   edges[k+1]-=np.trace(gp).real/(k+1)
 inv=[np.eye(d,dtype=complex)]
 for k in range(1,6):
  inv.append(-sum((A[j]@inv[k-j] for j in range(1,k+1)),np.zeros((d,d),complex)))
 z=[]
 for k in (1,2,3):
  ell=2*k;logc=sum(j*np.einsum('ij,ji->',inv[ell-j],A[j])for j in range(1,ell+1))/ell
  assert abs(logc.imag)<1e-8
  z.append(float(-k*(edges[k]+logc.real)))
 return z

def direct(F,M,p,k):
 B=lambda i,j:F[i*p:(i+1)*p,j*p:(j+1)*p]
 groups=[a for a in product(range(M),repeat=k)if all(a[i]!=a[(i+1)%k]for i in range(k))]
 t=0j
 for a in groups:
  for b in groups:
   P=np.eye(p,dtype=complex)
   for i in range(k):
    P=P@B(a[i],b[i])@B(a[(i+1)%k],b[i]).conj().T
   t+=np.trace(P)
 return t
counts=dict(direct_block_cycles=0,gram_hs=0,asymptotic_scale_rows=0,adverse_untrimmed_mismatch=0)
for D,M,p,a in [(1.4,3,2,.75),(2.3,4,2,.85),(1.6,4,2,.98)]:
 F=Fflat(D,M,p,a);z=coeff(F,M,p)
 for k in (2,3):
  assert abs(z[k-1]-direct(F,M,p,k))<2e-10
  counts['direct_block_cycles']+=1
rows=[]
for D,M,p in [(8,6,6),(16,8,7),(32,13,8),(64,22,8),(128,38,10)]:
 alpha=1-1/np.sqrt(D);F=Fflat(D,M,p,alpha);l=np.linalg.eigvalsh(F.conj().T@F);z=coeff(F,M,p)
 assert abs(sum(l)-D*alpha**2)<1e-9
 assert abs(z[0])<1e-9
 counts['gram_hs']+=2
 # Finite low D may not yet be in the leading sign regime; record it,
 # then check the largest computed scales rather than asserting uniformity.
 rows.append(dict(D=D,M=M,quadrature=p,alpha=float(alpha),op=float(max(l)),gram2_overD=float(np.sum(l*l)/D),Z2_overD=z[1]/D,Z3_overD=z[2]/D))
 counts['asymptotic_scale_rows']+=1
assert rows[-1]['Z2_overD']<0 and rows[-1]['Z3_overD']>0
assert abs(rows[-1]['Z3_overD']-2)<abs(rows[0]['Z3_overD']-2)
# No proper cell cycles at one cell; proves why the true fine partition
# and pinching argument cannot be dropped even for a nonzero flat chart.
z=coeff(Fflat(2,1,7,.99),1,7);assert max(map(abs,z))<1e-9
counts['adverse_untrimmed_mismatch']+=1
print(json.dumps(dict(counts=counts,finite_rows=rows,scope='direct finite block cycles and flat quadrature Bass coefficient diagnostics, not the actual W6 asymptotic',status='PASS'),sort_keys=True))
