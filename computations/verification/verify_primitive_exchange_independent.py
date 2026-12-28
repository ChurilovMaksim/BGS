#!/usr/bin/env python3
"""Independent chronology and finite true-vs-flat bridge replay (no asymptotic inference)."""
from itertools import product, permutations
from collections import Counter
import math
import mpmath as mp
import numpy as np
from verify_sparse_position_relation import native
mp.mp.dps=230
def need(test,msg):
 if not test:raise RuntimeError(msg)
def sector(z):
 a=mp.arg(z)/(mp.pi/4);j=int(mp.floor(a));near=int(mp.nint(a))
 return (1,near%8) if abs(a-near)<mp.mpf('1e-204') else (0,j%8)
def local(U,a,b,u,v):
 return U[u,a]*mp.conj(U[u,b])*U[a,v]*mp.conj(U[b,v])
def literal(N,m,times):
 U=native(N);P=mp.matrix([[abs(U[u,v])**2 for v in range(N)] for u in range(N)])
 gs=[(times[(q+1)%2]-times[q])%m-2 for q in range(2)];Br=[P**g for g in gs]
 I=mp.mpf(1)/N
 def amp(path):
  a=mp.mpc(1)
  for i in range(m):a*=U[path[i],path[(i+1)%m]]
  return a
 K={(a,b,u,v):local(U,a,b,u,v) for a,b,u,v in product(range(N),repeat=4)}
 sectorK={idx:sector(z) for idx,z in K.items()}
 D=[mp.mpc(0) for _ in range(3)];A=[mp.mpc(0) for _ in range(3)];A0=[mp.mpc(0) for _ in range(3)];f={}
 for x in product(range(N),repeat=m):
  key=tuple(sorted(Counter((x[i],x[(i+1)%m]) for i in range(m)).items()))
  if key not in f:f[key]=amp(x)
  fx=f[key];D[0]+=abs(fx)**2
  a,b=(x[t] for t in times)
  if a==b:continue
  y=list(x);y[times[0]],y[times[1]]=b,a
  fy=amp(y);z=fx*mp.conj(fy);i,j=times
  kind=1 if sectorK[a,b,x[i-1],x[(i+1)%m]]==sectorK[a,b,x[j-1],x[(j+1)%m]] else 2
  D[kind]+=z
 for u,v,w,l in product(range(N),repeat=4):
  L=Br[0][v,w]*Br[1][l,u]
  for a,b in product(range(N),repeat=2):
   z=P[u,a]*P[a,v]*P[w,b]*P[b,l];A[0]+=L*z;A0[0]+=I*I*z
   if a==b:continue
   z=K[a,b,u,v]*mp.conj(K[a,b,w,l]);kind=1 if sectorK[a,b,u,v]==sectorK[a,b,w,l] else 2;A[kind]+=L*z;A0[kind]+=I*I*z
 errs=[abs(A[i]-D[i]) for i in range(3)]
 need(max(errs)<mp.mpf('1e-199'),'full true cyclic path contraction disagrees with bridge')
 need(abs(A0[0]-1)<mp.mpf('1e-200') and abs(A0[1]+A0[2])<mp.mpf('1e-200'),'unrestricted flat not calibrated')
 need(mp.re(A[1])>0 and mp.re(A[2])<0 and max(abs(mp.im(x)) for x in A)<mp.mpf('1e-190'),'real sign failure')
 gap=max(abs(b[i,j]-I) for b in Br for i,j in product(range(N),repeat=2))
 need(gap>mp.mpf('1e-212'),'actual bridge is indistinguishable from surrogate J (missing literal kick)')
 return float(mp.log10(gap)),len(f)
def random_four():
 # Independently sum four-centre cycles in x (3^8, 3^12); compare contraction of endpoint gates by tensor network.
 import string
 rng=np.random.default_rng(20261228);res=0
 for n,m,ts in ((3,8,[0,2,4,6]),(3,12,[0,3,6,9])):
  z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));U=np.linalg.qr(z)[0];P=abs(U)**2
  paths=np.indices((n,)*m,dtype=np.int8).reshape((m,-1));roll=np.roll(paths,-1,axis=0);amps=U[paths,roll].prod(axis=0)
  K=np.einsum('ua,ub,av,bv->abuv',U,U.conj(),U,U.conj())
  def cell(a):return np.floor((np.angle(a)%(2*np.pi))/(np.pi/4)).astype(int)
  flat=[];true=[]
  labels=string.ascii_lowercase
  for alt in ('identity','required','matched','any','nonempty','nonempty_match'):
   # Pair 01 and 23; both support changes must have two distinct labels; all bins in this finite diagnostic.
   total=0j
   for z0,z1 in product(range(2),repeat=2):
    if alt=='identity' and z0+z1:continue
    if alt=='required' and z0+z1!=2:continue
    if alt.startswith('nonempty') and not (z0+z1):continue
    y=paths.copy();active=np.ones(paths.shape[1],dtype=bool)
    for j,d in enumerate((z0,z1)):
     if not d:continue
     t,s=ts[2*j:2*j+2];a,b=paths[t],paths[s];y[t],y[s]=b,a
     active&=(a!=b)
     if alt in ('matched','nonempty_match'):active&=(cell(K[a,b,paths[t-1],paths[(t+1)%m]])==cell(K[a,b,paths[s-1],paths[(s+1)%m]]))
    total+=np.sum((amps*np.conj(U[y,np.roll(y,-1,axis=0)].prod(axis=0)))[active])
   # Distinct internal construction on N^8 endpoint contexts, using einsum for the link seam:
   Iden=np.einsum('ua,av,wb,bl->uvwl',P,P,P,P,optimize=True)
   Swap=np.zeros((n,)*4,complex);Mat=Swap.copy()
   for a,b in permutations(range(n),2):
    g=K[a,b];prod4=np.einsum('uv,wl->uvwl',g,g.conj());Swap+=prod4;Mat+=prod4*(cell(g)[:,:,None,None]==cell(g)[None,None,:,:])
   X=(Iden if alt=='identity' else Swap if alt=='required' else Iden+(Mat if alt in ('matched','nonempty_match') else Swap))
   gs=[(ts[(j+1)%4]-ts[j])%m-2 for j in range(4)]
   def evaluate(flat):
    links=[np.ones((n,n))/n if flat else np.linalg.matrix_power(P,g) for g in gs]
    def run(A):return np.einsum('abcd,efgh,bc,de,fg,ha->',A,A,*links,optimize=True)
    return run(X)-(run(Iden) if alt.startswith('nonempty') else 0)
   v=evaluate(False);w=evaluate(True)
   need(abs(total-v)<3e-10,'four-centre cyclic chronological mismatch')
   if alt=='nonempty':need(abs(w)<3e-11,'compulsory active flat union not zero')
   if alt=='nonempty_match':need(w.real>0 and abs(w.imag)<3e-11,'zero flat matched sign')
   res+=1
 return res
def main():
 a=literal(3,6,[1,4]);b=literal(3,8,[1,5]);k=random_four()
 print(f'PASS: two literal N=3 (230-digit actual nonzero 1e-80 kick) direct full-word physical m=6,8 sums vs exact, not flat, bridges/phase partition; log10 actual bridge deviations from J = {a[0]:.1f}, {b[0]:.1f}. Uniform unrestricted swap exactly cancels under J; actual matched & opposite signs verified. {k} further generic nonflat two-pair/compulsory-union chronological comparisons including touching endpoint identities and cyclic seam. Finite tests only.')
if __name__=='__main__':main()
