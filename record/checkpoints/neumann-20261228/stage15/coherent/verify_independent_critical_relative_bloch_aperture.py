#!/usr/bin/env python3
"""Independent numerical controls for e97f243a; no author helpers or external inputs."""
import sys
if not __debug__ or sys.flags.optimize or len(sys.argv)!=1: raise RuntimeError('unoptimized, no-argument invocation required')
import math, json, cmath, random
from fractions import Fraction as F
from decimal import Decimal as D, localcontext
from collections import Counter
from itertools import product
import numpy as np
import scipy.linalg as la
counts=Counter()
def ck(s,b):
 if not b: raise RuntimeError(s)
 counts[s]+=1
rng=random.Random(729053)
with localcontext() as ctx:
 ctx.prec=105
 lam=D(3)+2*D(2).sqrt(); eta=D('1e-63');delta=D('1e-69'); A=lam*(1-D('1e-64')); K=1+10*eta; tau=D('1e-80');le=lam.ln()
 ck('source_constants_not_lost_to_floating_point',A<lam and A.ln()/le>1-eta and (K-eta)*(1-eta)>1+7*eta and 12*delta/(1-A/lam)<D('.5') and eta*D(4).ln()/le>D('1e-65'))
 for M in [0,1,16,41,1048576,10**70,10**96,10**182,10**310]:
  Lcut=10**7*F(1,10**80)*M+100; l=math.ceil(Lcut)+1; B=16*M+2
  ck('actual_column_Dyson_budget_at_first_omitted_order',F(6000,10**80)*(1+F(B,l))<F(1,10))
  ck('actual_relative_net_shift_in_physical_representative',9*math.ceil(10**7*F(1,10**80)*M+100) <= F(1,10**69)*M+909)
 for H in (8,17,32,49,82):
  for stress in (False,True):
   ar=lam*(1-(D('.015') if stress else D('1e-64'))); de=D('.0001') if stress else delta
   for j in range(H+1):
    V=[D(41)**23*(ar**(-r)+ar**(-(H-r)))+D(82) for r in range(H+1)]
    conv=sum(lam**(-abs(r-j))*V[r] for r in range(H))
    ck('true_two_sided_open_mass_in_weighted_Green_norm',6*de*conv<V[j]/2)
   # Iterate inhomogeneous mixed-end boundary recurrence, signed perturbations.
   rate=[[D(rng.randrange(-1000,1001))/1000 for _ in range(2)] for t in range(H)]
   source=[[D(rng.randrange(-14,15)) for _ in range(2)] for t in range(H)]
   S=[D(0)]*(H+1);U=S[:];S[0]=D(41)**23;U[H]=-S[0]*D('.7'); L=D(14)
   for _ in range(24):
    q=[max(abs(s),abs(u)) for s,u in zip(S,U)];
    for t in range(H): S[t+1]=S[t]/lam+de*q[t]*rate[t][0]+source[t][0]
    for t in range(H-1,-1,-1): U[t]=(U[t+1]-de*q[t]*rate[t][1]-source[t][1])/lam
   for j,(s,u) in enumerate(zip(S,U)):
    ck('two_different_open_endpoint_bounds_backwards_and_forwards',max(abs(s),abs(u))<= D(3)*(D(41)**23*(ar**(-j)+ar**(-(H-j)))+L))

def matvec(T,x):return (T[0]*x[0]+T[1]*x[1],T[2]*x[0]+T[3]*x[1])
def mul(A,B):return(A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3])
def invvec(A,x):
 det=A[0]*A[3]-A[1]*A[2];n=matvec((A[3],-A[1],-A[2],A[0]),x);return(F(n[0],det),F(n[1],det))
def cent(k,n):return (k+n//2)%n-n//2
T=(3,2,4,3); idT=(1,0,0,1);actual_aliases=0
for n,m in product((7,9,41),(2,3,4,7)):
 tm=idT
 for _ in range(m):tm=mul(tm,T)
 H=(tm[0]-1,tm[1],tm[2],tm[3]-1);Ht=(H[0],H[2],H[1],H[3]);q=(1,0)
 for sample in range(140):
  w=(rng.randrange(-n//2,n//2),rng.randrange(-n//2,n//2));z=w;vseq=[]
  for t in range(m):
   v=(rng.randrange(-4,5),rng.randrange(-4,5));vseq.append(v);a=matvec(T,z);z=(a[0]+v[0],a[1]+v[1])
  # The two-sided Fourier selector has one exact deck residue, compared here to solving the full lattice equation directly.
  if sample%2==0:
   fix=(cent(w[0]-z[0],n),cent(w[1]-z[1],n));prev=vseq[-1];vseq[-1]=(prev[0]+fix[0],prev[1]+fix[1]);z=(z[0]+fix[0],z[1]+fix[1])
  bmod=(w[0]-z[0],w[1]-z[1]);
  if sample%2==0: ck('unmarked_scalar_selection_uses_literal_N_multiple_closing_impulse',bmod[0]%n==0 and bmod[1]%n==0)
  atail=(rng.randrange(-4,5),rng.randrange(-4,5)); dk=matvec(H,atail)
  for good in (True,False):
   mark=(bmod[0]-n*dk[0]+(0 if good else n),bmod[1]-n*dk[1]);
   relift=invvec(H,(F(w[0]-z[0]-mark[0],n),F(w[1]-z[1]-mark[1],n)))
   ok=all(t.denominator==1 for t in relift)
   ck('integer_recenter_agrees_with_true_annihilator_selection',ok==good)
   if ok:
    y0=(w[0]+n*int(relift[0]),w[1]+n*int(relift[1]));y=y0;zcheck=w
    for v in vseq:
     a=matvec(T,y);y=(a[0]+v[0],a[1]+v[1]);b=matvec(T,zcheck);zcheck=(cent(b[0]+v[0],n),cent(b[1]+v[1],n))
     ck('physical_centered_adaptive_cap_survives_each_genuine_relift',tuple(cent(x,n) for x in y)==zcheck and abs(zcheck[0])<=abs(y[0]) and abs(zcheck[1])<=abs(y[1]));actual_aliases+=y!=zcheck
    ck('unique_raw_fourier_closed_lift_vs_centered_mod_loop',(y[0]+mark[0],y[1]+mark[1])==y0)
ck('negative_confusing_a_physical_center_with_whole_integer_lift',actual_aliases>4000)
for n in (7,9,15):
 # Noncommuting physical ordinary Weyls. Conjugate the three kick modes by nontrivial independent twist phases.
 omega=2j*math.pi/n;D0=np.diag(np.exp(omega*np.arange(n)));J=np.roll(np.eye(n,dtype=complex),1,axis=0);W=[np.linalg.matrix_power(D0,k)@np.linalg.matrix_power(J,c) for k,c in product(range(n),repeat=2)]; frame=np.stack([m.reshape(-1)/math.sqrt(n) for m in W],axis=1)
 for phase in ((.1,.37,-.29),(-.42,.09,.16)):
  # Hermitian genuine noncommuting Weyl kick for a finite stress; coefficients a three-mode stress, not literal physical amplitudes.
  h=sum((a*(np.exp(1j*t)*W[s]+np.exp(-1j*t)*W[s].conj().T) for t,a,s in zip(phase,[.5,.27,.11],[n,1,n+1])),np.zeros((n,n),complex));u=la.expm(1j*n*.02*h);G=frame.conj().T@np.kron(u,u.conj())@frame
  ck('actual_twisted_quantum_kick_preserves_scalar_and_reducing_complement',np.linalg.norm(G[0,:]-np.eye(n*n)[0,:])+np.linalg.norm(G[:,0]-np.eye(n*n)[:,0])<2e-12)
  ck('entire_projected_blocks_contract_not_entrywise_mask_inference',np.linalg.norm(G[:7,:7],ord=2)<1+2e-12 and np.linalg.norm(G.conj().T@G-np.eye(n*n))<3e-11)
for q in (4,7,13,28,61):
 # Finite positive grid carrying an undetectable high oscillation, integrated against true (not formal) product Fejer.
 n=q*12;x=np.arange(n)/n;density=1+.8*np.cos(2*np.pi*(q+1)*x);y=x-0.1234;ker=np.abs(np.sum(np.exp(2j*np.pi*y[:,None]*np.arange(q)),axis=1))**2/q
 ck('constant_positive_Fejer_convolution_with_high_singular_oscillation',abs(np.dot(ker,density)/n-1)<1e-12)
 ck('thin_side_alone_can_remain_bad_even_if_other_side_large',density[0]>1.7)
 for pos,width in product((0,.091,.224),(.081,.24,.63)):
  dis=(x-pos)%1;use=dis<width;err=abs(np.mean(density[use])-1);ck('sharp_rectangle_boundary_depends_on_two_actual_widths',err<16*math.log(2+q*width)/max(q*width,1))
print(json.dumps({'source_sha256':'e97f243a5bf54932746cd446a958c2c6214421cbd820f0fc1571b1b6e3b65e71','checks':dict(sorted(counts.items())),'scope':'Mixed-end integer lift and open Green proof guards; three-mode quantum finite stress not literal asymptotic or fixed-pin value.'},sort_keys=True))
