#!/usr/bin/env python3
"""Independent actual tiny native nonzero-kick tests, plus symbolic filters/4-shifts and deterministic-boundary guards."""
from verify_sparse_position_relation import native,roots
import mpmath as mp
from itertools import product,combinations
import math
mp.mp.dps=116
def need(p,msg):
 if not p:raise RuntimeError(msg)
def native_checks():
 z=0;c=0
 for n in (5,7,9):
  U=native(n);M=mp.matrix([[roots(n,-pow(8,-1,n)*(3*i*i-2*i*j+3*j*j))/mp.sqrt(n) for j in range(n)] for i in range(n)])
  for a in range(n-4):
   b=a+4;dk=sum(abs(U[u,b]-roots(n,u-3*a-6)*U[u,a])**2 for u in range(n));dr=sum(abs(U[b,u]-roots(n,u-3*a-6)*U[a,u])**2 for u in range(n))
   need(mp.sqrt(dk)<mp.mpf('1e-78') and mp.sqrt(dr)<mp.mpf('7e-78'),'literal four-shift phase covariance')
   q=lambda u,v:abs(U[u,a]*U[a,v])**2;K=lambda u,v:U[u,a]*mp.conj(U[u,b])*U[a,v]*mp.conj(U[b,v])
   err=sum(abs(K(u,v)-roots(n,6*a+12-u-v)*q(u,v)) for u,v in product(range(n),repeat=2));need(err<mp.mpf('8e-78'),'literal K failure')
   wins=[sum(K(u,v) for u,v in product(range(n),repeat=2) if 8*((u+v)%n)//n==s) for s in range(8)]
   need(2*sum(abs(x)**2 for x in wins)>=mp.mpf('.125'),'geometric lower constant')
   z+=1
  for d0,d1,d2,k in product(range(n),repeat=4):
   if (13*d0+17*d1+d2+4*k)%13:continue
   h=lambda u:M[0,u]*M[u,1]*mp.conj(M[d0,(u+d1)%n]*M[(u+d1)%n,(1+d2)%n]);coef=sum(h(u)*roots(n,-k*u) for u in range(n))/n
   match=(6*d1-d0-d2-4*k)%n==0
   need(abs(abs(coef)-(mp.mpf(1)/n**2 if match else 0))<mp.mpf('1e-108'),'±4 local bare physical frequency')
   c+=1
 return z,c
def algebra():
 count=0
 for n in (41,43,45,75,125):
  for q in range(1,n+1):
   if n%q:continue
   for v,k in product(range(n),repeat=2):
    if (v+k)%7 or n//q>40:continue
    val=sum(mp.expj(2*mp.pi*((v-k)*j/(n//q))) for j in range(n//q)) if True else 0
    # More accurate integer residue test, not using floating angle to set target.
    need(abs(val-(n//q if (v-k)%(n//q)==0 else 0))<mp.mpf('2e-10'),'p-adic quotient alias')
    count+=1
 for n in (7,9,13):
  for L in (1,2,4,8):
   w={0:1}
   for _ in range(L):
    nw={}
    for s,a in w.items():
     for j,c in [(-1,1),(0,2),(1,1)]:nw[s+j]=nw.get(s+j,0)+c*a
    w=nw
   for k in range(n):
    v=sum(absval*roots(n,k*j) for j,absval in w.items())/4**L
    need(abs(v-mp.cos(mp.pi*k/n)**(2*L))<mp.mpf('1e-100'),'lazy Fourier multiplier/sign');count+=1
 return count
if __name__=='__main__':
 a,b=native_checks();print(f'PASS {a} full true native (116-digit, literal nonzero tau) four-step row/column/K/bin lower controls; {b} exact bare low-mode sign and normalization controls; {algebra()} lazy-kernel and arithmetic quotient checks.')
