#!/usr/bin/env python3
"""Finite, no-argument, fail-closed controls for actual winding and the all-group argument."""
import sys
if not __debug__ or sys.flags.optimize or len(sys.argv)!=1: raise RuntimeError('unoptimized, no-argument run required')
from pathlib import Path
from collections import Counter
import hashlib,json,itertools,math,random
import numpy as np
from scipy.linalg import schur
import mpmath as mp
src='native_inverse_polylogarithmic_escape_from_every_proper_closed_projective_subgroup.md'
sha='e579cbc09b7673b8fb7da47f94256e2f5019c47aea06177edaacd7b4935382fd'
root=Path(__file__).resolve().parent
for f in (root/src,root.parent.parent/'mathematics'/'fixed-map'/src):
 if f.is_file() and hashlib.sha256(f.read_bytes()).hexdigest()!=sha: raise ValueError('frozen theorem source mismatch')
C=Counter();seed=12961878;rng=random.Random(seed);rg=np.random.default_rng(seed)
def ck(k,ok):
 if not ok: raise ArithmeticError(k)
 C[k]+=1
def mul(A,x): return (A[0][0]*x[0]+A[0][1]*x[1],A[1][0]*x[0]+A[1][1]*x[1])
def add(x,y,t=1):return (x[0]+t*y[0],x[1]+t*y[1])
def mm(A,B):return tuple(tuple(sum(A[i][r]*B[r][j] for r in range(2)) for j in range(2)) for i in range(2))
I=((1,0),(0,1));L=((3,-4),(-2,3));B=((3,2),(4,3));Bi=((3,-2),(-4,3));norm=lambda x:max(map(abs,x))
def tor(x,m):return max(min(int(z)%m,(-int(z))%m) for z in x)
def un(n):return np.linalg.qr(rg.normal(size=(n,n))+1j*rg.normal(size=(n,n)))[0]
def circ(n,t):return np.exp(2j*np.pi*(np.asarray(t)%n)/n)
# True finite odd physical anchor homotopy margin, signed-time covariance of bare physical Weyls,
# native coefficients, and nonzero literal small-level kick read by high precision, not double precision.
mp.mp.dps=160
def native(n):
 i=np.arange(n);ih=pow(2,-1,n);i8=pow(8,-1,n)
 M=circ(n,-i8*(3*i[:,None]**2-2*i[:,None]*i[None,:]+3*i[None,:]**2))/math.sqrt(n)
 def W(k,l):
  v=np.zeros((n,n),complex);v[i,(i+l)%n]=circ(n,k*(i+ih*l));return v
 k,l=1,0;W1,W2=W(-k,-l),W(0,-1);K=W1@W2@W1.conj().T@W2.conj().T
 ck('actual_odd_physical_bare_signed_anchor_flux_index_and_literal_kick_margin',
    abs(sum(np.angle(np.linalg.eigvals(K)))/(2*np.pi)+1)<8e-10 and
    np.linalg.norm(K-np.eye(n),2)+4e-76<.25)
 for j in (-13,-3,-1,0,1,3,13):
  T=I
  for _ in range(abs(j)):T=mm(B if j>=0 else Bi,T)
  # This physical quadratic chirp sends the discrete midpoint mode (k,l) to B(k,l).
  # Check both ordinary-frame labels of the COMMON signed j-step metaplectic conjugator.
  A=np.linalg.matrix_power(M,j)
  V=[A@X@A.conj().T for X in (W1,W2)]
  K1=V[0]@V[1]@V[0].conj().T@V[1].conj().T
  ck('both_boosted_native_anchors_same_frame_preserve_unit_flux',np.linalg.norm(K1-A@K@A.conj().T,2)<1e-10 and abs(round(sum(np.angle(np.linalg.eigvals(K1)))/(2*np.pi)))==1)
  a,b=mul(T,(1,0)),mul(T,(0,1))
  ck('actual_metaplectic_chirp_both_labels_not_mixed_clock',max(np.linalg.norm(V[i]-W(*((-z)%n for z in t)),2) for i,t in enumerate((a,b)))<1e-10)
  ck('exact_signed_dual_boosts_and_primitive_area',a[0]*b[1]-a[1]*b[0]==1 and abs(np.trace(W(*(z%n for z in b))))<1e-8)
 # Actual first Fourier coefficient of the W6 Hamiltonian at (0,1), and an entry of the kicked native
 # unitary at sliver tau; use first Dyson term with absolute entry error <=exp(ntau*3)*(ntau*3)^2/2.
 h={}
 def ins(k,v):h[k]=h.get(k,0)+v
 ins((7,0),mp.mpf('.5'));ins((-7,0),mp.mpf('.5'));ins((0,0),-mp.mpf('.1'))
 for k,ak in ((0,1),(7,-mp.mpf('.5')),(-7,-mp.mpf('.5'))):
  for j,aj in ((0,1),(1,mp.mpf('.5')),(-1,mp.mpf('.5'))):
   v=ak*aj;u=k+j;ins((u,0),v/10);ins((u+1,0),v/(200j));ins((u-1,0),-v/(200j))
   ins((u,1),v*mp.mpc(-3,-4)/1000);ins((u,-1),v*mp.mpc(-3,4)/1000)
 def em(t):return mp.exp(2j*mp.pi*t/n)
 def Ma(x):return em(-i8*((3*x*x)%n))/mp.sqrt(n)
 hm=sum(v*em(k*((ih*l)%n))*Ma(l%n) for (k,l),v in h.items());tau=mp.mpf('1e-80');err=mp.exp(3*n*tau)*(3*n*tau)**2/2
 ck('actual_nonzero_literal_finite_map_not_generic_random_unitary',sum(map(abs,h.values()))<3 and abs(hm*n*tau)>10**12*err and abs((Ma(0)+1j*n*tau*hm)-Ma(0))>mp.mpf('1e-82'))
 mp.mp.dps=160
for n in (41,83):native(n)
# Explicit true anchor modulus lower bounds plus the exact signed integral Bezout: 7e1 - 3Be2 + 9e2 = e1.
for m in (11,23,41,73):
 for x,y in itertools.product(range(m),repeat=2):
  if 10*tor((x,y),m)<m:continue
  w=max(abs(1-circ(m,j)) for j in (y,7*x,2*x+3*y));ck('native_three_character_common_macroscopic_separation_not_axis_assumption',13*w+1e-12>=2*math.sin(math.pi/10) and (7*x-3*(2*x+3*y)+9*y)%m==x%m)
# Finite-abelian torsion witnesses: coordinate Haar mass, longest inactive examples, and odd half disjunction.
def gen(m,gs):
 T={(0,0)}
 for v in gs:T={( (x[0]+j*v[0])%m,(x[1]+j*v[1])%m) for x in T for j in range(m)}
 return T
for m in list(range(2,32))+[37,41,43,51,61,73,81,101]:
 for gs in [[(1,0)],[(1,3)],[(0,m//2)],[(1,3),(2,6)],[(2,3),(5,7)]]:
  T=gen(m,gs)
  if len(T)==1:continue
  if len(T)%2==0:ck('exact_even_torsion_contains_nonzero_half',any(x!=(0,0) and all(2*i%m==0 for i in x) for x in T))
  else:
   x=min((x for x in T if x!=(0,0)),key=lambda x:tor(x,m));roots=[y for y in T if tuple((2*z)%m for z in y)==x]
   ck('odd_group_unique_half_and_shortest_point_near_nonzero_half',len(roots)==1 and
      min(tor(((2*roots[0][0]-m*a),(2*roots[0][1]-m*b)),2*m) for a,b in [(0,1),(1,0),(1,1)])==tor(x,m)
      and tor(x,m)*math.sqrt(len(T))<=2.1*m)
  for J in (1,9,23):
   cnt=dict.fromkeys(T,0);powL=I
   for j in range(J):
    nactive=0
    for t in T:
     active=(10*tor(mul(powL,t),m)>=m);cnt[t]+=int(active);nactive+=int(active)
    ck('true_hyperbolic_torsion_group_haar_active_each_clock',2*nactive>=len(T))
    powL=mm(L,powL)
   ck('one_common_torsion_survives_all_date_average',4*max(cnt.values())>=J and cnt[(0,0)]==0)
# Test the two opposed cutoff gates on a nonstationary distribution where the first alone fails.
for m in (11,13,17,19,23,29,37):
 for shift in range(1,m):
  a=np.linspace(0,1,m)[rg.permutation(m)];a=(a>.30).astype(float);b=np.roll(a,-shift)
  f=np.minimum(a,1-b)
  ck('two_sided_gate_covers_every_invariant_orbit_not_one_sided_lookalike',
     np.max(f+np.roll(f,-shift))<=1 and np.mean(f)<=.5 and np.max(a+np.roll(a,-shift))>1)
# Positive joint tracial measure by separate COMPLEX spectral resolutions of arbitrary block internal maps.
def blockU(sig,b):
 k=len(sig);A=np.zeros((b*k,b*k),complex)
 for i,j in enumerate(sig):A[b*j:b*(j+1),b*i:b*(i+1)]=un(b)
 return A
def law(A,B):
 n=len(A);T,Z=schur(A,output='complex');S,H=schur(B,output='complex')
 return np.diag(T),np.diag(S),abs(Z.conj().T@H)**2/n
for k in (3,5,7,9,12):
 for d in (1,2,3):
  b=2;a=np.arange(k);s=(a+1)%k;t=(a+d)%k;U,V=blockU(s,b),blockU(t,b);n=k*b
  u,v,P=law(U,V);ck('positive_joint_tracial_measure_for_noncommuting_internal_maps',np.min(P)>=0 and abs(P.sum()-1)<1e-12 and np.linalg.norm(U@V-V@U)>.2)
  for x,y in itertools.product(range(-3,4),repeat=2):
   w=np.trace(np.linalg.matrix_power(U,x)@np.linalg.matrix_power(V,y))/n;z=(u**x)@P@(v**y)
   ck('ordered_joint_fourier_exact_with_both_signed_powers',abs(w-z)<3e-12)
   if (x+d*y)%k:
    ck('transitive_commuting_sheet_lattice_exact_annihilator_even_with_noncommuting_blocks',abs(w)<1e-12 and abs(z*(1-circ(k,x+d*y)))<4e-12)
 # Negative: noncommuting sheets move some block a distance at least sqrt(2), even after common gauge.
 a=np.arange(k);s=(a+1)%k;t=a.copy();t[[0,1]]=t[[1,0]];U,V=blockU(s,2),blockU(t,2)
 ck('sheet_commutator_nontrivial_operator_obstruction',np.max(abs((s[t]-t[s])))>0 and np.linalg.norm(U@V@U.conj().T@V.conj().T-np.eye(2*k),2)>1.414)
# Positive ordered spectral law is linear on orbit mixture, allowing heterogeneous stabilizers and trivial components.
for n0 in (1,3):
 ks=(1,3,5,7);offset=0
 for k in ks:offset+=k
 perm1=[];perm2=[];off=0
 for k in ks:
  for i in range(k):
   perm1.append(off+(i+1)%k);perm2.append(off+(i+n0)%k)
  off+=k
 U,V=blockU(perm1,2),blockU(perm2,2)
 for p,q in itertools.product(range(-3,4),repeat=2):
  w=np.trace(np.linalg.matrix_power(U,p)@np.linalg.matrix_power(V,q));off=0;z=0j
  for k in ks:
   m=2*k;X,Y=U[off:off+m,off:off+m],V[off:off+m,off:off+m];zz=np.trace(np.linalg.matrix_power(X,p)@np.linalg.matrix_power(Y,q))
   if (p+q*n0)%k: ck('heterogeneous_orbit_law_no_common_stabilizer_assumed',abs(zz)<1e-11)
   z+=zz;off+=m
  ck('different_torsion_group_orbits_can_be_mixed_before_witness',abs(w-z)<1e-11)
# Kernel of POVM multiplication regardless of rough prior symbol, normalized without a dimension leak.
for n in (3,9,19,41):
 H=un(2*n);J=H[:,:n];T=J.conj().T;PP=J@T
 for s in range(10):
  f=np.exp(1j*rg.normal(size=len(J))*(.07 if s%2 else .5));g=np.exp(1j*rg.uniform(-np.pi,np.pi,len(J)))
  AA=lambda h:T@(h[:,None]*J);A=AA(f)
  defect=np.linalg.norm((np.eye(2*n)-PP)@(f[:,None]*J),'fro')/math.sqrt(n)
  ck('native_symbol_dilation_identity_no_frequency_cost',abs(defect**2-(1-np.linalg.norm(A,'fro')**2/n))<4e-14)
  ck('signed_fixed_generator_telescope_independent_of_prior_symbol',np.linalg.norm(AA(g)@A-AA(f*g),'fro')/math.sqrt(n)<=defect+2e-14)
# Exact signed-boost digit words, with high-precision rounding only of the two one-time real projections.
rt=mp.sqrt(2);lam=3+2*rt
def digits(h):
 R=max(1,norm(h));u=((mp.mpf(h[0])+mp.mpf(h[1])/rt)/2,(mp.mpf(h[1])+mp.mpf(h[0])*rt)/2)
 s=(h[0]-u[0],h[1]-u[1]);J=int(mp.ceil(mp.log(16*(R+2))/mp.log(lam)));path=[]
 proj=lambda v,j:tuple(int(mp.nint(x*lam**(-j))) for x in v)
 hu,hs=proj(u,0),proj(s,0)
 def append_digit(k,P):
  for i in (0,1):
   if k[i]:
    v=(P[0][i],P[1][i]);comp=(P[0][1-i],P[1][1-i]);path.extend([(v if k[i]>0 else (-v[0],-v[1]),comp)]*abs(k[i]))
 append_digit(add(add(h,hu,-1),hs,-1),I)
 for v,A in ((u,B),(s,Bi)):
  P=I
  for j in range(J):
   a=add(proj(v,j),mul(A,proj(v,j+1)),-1);ck('bounded_digits_each_orientation_including_negative_time',norm(a)<=6)
   append_digit(a,P);P=mm(P,A)
  ck('both_signed_projections_really_truncate',proj(v,J)==(0,0))
 total=(0,0);length=0
 for step,comp in path:
  base=total;total=add(total,step);length+=norm(step)
  ck('full_path_and_other_anchor_in_central_outer_guard',max(norm(add(base,comp)),norm(add(total,comp)),norm(total))<=300*R)
 ck('whole_path_exact_integer_endpoints_and_logarithmic_length',total==h and len(path)<=26*(1+J) and length<=300*R)
for bits in (1,3,9,17,47,95,160,287):
 for j in range(9): digits(tuple(rng.randint(-2**bits,2**bits) for _ in range(2)))
def conjperm(p,S):return {p[x] for x in S}
for k in (2,3,5,7,41,83):
 S=set(range(k//2));a=len(S)/k;X=np.array([float(i in S)-a for i in range(k)])/math.sqrt(a*(1-a));ck('centered_union_vectors_have_no_hidden_rank_cost',abs(np.dot(X,X)/k-1)<1e-13 and np.max(abs(X))<=2)
 for _ in range(40):
  p=rg.permutation(k);q=rg.permutation(k);df=len(conjperm(p,S)^conjperm(q,S))/(k*a*(1-a));ham=np.mean(p!=q)
  ck('Hamming_cost_of_half_block_observable_in_uniform_HS',df<=5*ham+1e-13)
print(json.dumps({'proof':sha,'counts':dict(sorted(C.items())),'scope':'Native finite flux/W6 nonzero kick and signed boost controls; ordered tracial orbit laws, torsion gate and covering/digit controls. Finite examples do not test the asymptotic group-uniform lower bound or the BGS limit.'},sort_keys=True))
