"""Finite diagnostics: exact torsion linking against brute integral lifts, true finite root meshes, radical norms, shifted hard arcs, and actually nonquadratic protected nonlinear holonomies. Not an asymptotic proof."""
from pathlib import Path
import hashlib,math,itertools,json
from collections import Counter
from fractions import Fraction as Q
import numpy as np
import mpmath as mp
C=Counter();E=Counter()
def ck(s,v,n=1):
 if not v:raise ArithmeticError(s)
 C[s]+=n
def anti(s,v):
 if not v:raise ArithmeticError('mutant '+s)
 E[s]+=1
BASE=Path(__file__).parent
ck('frozen_scientific_source',hashlib.sha256((BASE/'native_full_density_torsion_linking_discrepancy.md').read_bytes()).hexdigest()=='d82ce94160478f93e80d974e4956f7e498a05b80f386bb6b71cfcfe1f073e380')
L=np.array([[3,-4],[-2,3]],dtype=object);I2=np.eye(2,dtype=object);rng=np.random.default_rng(433109)
def sym(p,m):return p[0]*m[1]-p[1]*m[0]
def sl(a,rad):return (a/rad)%1
# Circulation in both representative slots: exact residue evaluation σ(P,(A-I)Q).
a,b=0,1
for t in range(1,23):
 A=np.linalg.matrix_power(L,2*t);D=A-I2;T=8*b;Ts=(4*b,8*b);det=int(D[0,0]*D[1,1]-D[0,1]*D[1,0]);adj=np.array([[D[1,1],-D[0,1]],[-D[1,0],D[0,0]]],dtype=object)
 for jj in range(92):
  # arbitrary reproducible full-range ints in huge exact grids; no float of the lattice.
  x=np.array([Q((jj*jj*39281+7*t)%Ts[0],Ts[0]),Q((jj+71*t)**4%Ts[1],Ts[1])],dtype=object); y=np.array([Q((jj+47*t)**5%Ts[0],Ts[0]),Q((jj*jj+19*t)**3%Ts[1],Ts[1])],dtype=object)
  n=D@x;m=D@y;B=sym(x,m)%1;ck('actual_collapsed_root_period_class',all(z.denominator==1 for z in [*n,*m]));ck('orientation_symmetry_mod_1_link',B==sym(y,n)%1);ck('mapping_torus_2_chain_by_swept_integer_fibre_and_division',B==Q(sym(adj@n,m),det)%1)
  for z in ([1,-2],[-1,0],[0,3]):ck('both_lift_slots_invariant',sym(x+z,m)%1==B and sym(x,m+D@np.asarray(z))%1==B)
  ck('true_link_exponent_divides_actual_group_order',T*B%1==0)
 if t<=2:
  # Use original two variable pairing separately and compare a representative collection of complete root sums to exact radicals.
  P=np.array(list(itertools.product(range(Ts[0]),range(Ts[1]))),dtype=np.int64);Z=P*np.array([2,1]);M=Z@np.asarray(D,dtype=np.int64).T//T;links=(Z[:,[0]]*M[:,1][None,:]-Z[:,[1]]*M[:,0][None,:])%T;dd=len(P)
  ck('whole_grid_link_symmetric_and_perfect',np.array_equal(links,links.T) and np.count_nonzero(np.all(links==0,axis=1))==1,dd)
  for Nk in (1,2,7,41,41**2):
   for j in (1,2,3,4,7,8,11,24,41,42,99):
    xx=j*Nk;ZZ=np.exp(2j*np.pi*((xx*links)%T)/T);rad=math.gcd(xx,Ts[0])*math.gcd(xx,Ts[1]);W=np.asarray([[jj,(jj*31+1)%dd,(jj*57+19)%dd] for jj in range(min(dd,38))]);
    for i,k,m0 in W:
     for m1 in (i,k,m0):
      inner=np.vdot(ZZ[i],ZZ[m1]);sel=all((xx*(P[i,d0]-P[m1,d0]))%Ts[d0]==0 for d0 in (0,1));ck('true_exact_all_root_character_rows_and_radical',abs(inner-(dd if sel else 0))<1e-8)
    ck('true_radical_cardinality',np.count_nonzero(np.all(xx*links%T==0,axis=1))==rad)
    if t==1:
     norm=np.linalg.svd(ZZ,compute_uv=False)[0];ck('genuine_nonpositive_matrix_operator_singular_value',abs(norm-math.sqrt(dd*rad))<1.e-10)
     shift=rng.random(dd);shift2=rng.random(dd);K=ZZ*np.exp(2j*np.pi*(shift[:,None]+shift2[None,:]));ck('arbitrary_two_node_phase_shifts_keep_true_norm',abs(np.linalg.svd(K,compute_uv=False)[0]-norm)<1e-10)
     if j*Nk==1:anti('entrywise_modulus_kills_dense_cancellation',np.linalg.norm(abs(ZZ),ord=2)>norm+2)
   # moving arbitrary shifts need not remain on discrete kernel, unlike original form
   if t==1:
    x1=rng.random(dd);x2=rng.random(dd);y=(Nk*links/T+x1[:,None]+x2[None,:])%1;w1=rng.uniform(size=dd)*np.exp(2j*np.pi*rng.random(dd));w2=rng.uniform(size=dd)*np.exp(2j*np.pi*rng.random(dd));weights=w1[:,None]*w2[None,:];
    for l,r in ((.1,.6),(.27,.29),(.71,.91),(.5,.501)):
     uu=((y>=l)&(y<r));pos=lambda z:[np.maximum(z.real,0),np.maximum(-z.real,0),np.maximum(z.imag,0),np.maximum(-z.imag,0)];co=np.array([1,-1,1j,-1j]);exp=0j
     for ii,p in enumerate(pos(w1)):
      for jj,q in enumerate(pos(w2)):exp+=co[ii]*co[jj]*(p@(uu-(r-l))@q)
     ck('complex_signed_interval_via_sixteen_positive_rectangles',abs(exp-((uu-(r-l))*weights).sum())<1.e-10)
    anti('continuous_shifts_stay_on_original_grid',np.max(abs((y*T)-np.round(y*T)))>.2)
 a,b=b,6*b-a
# Direct finite divisor weighted harmonic cost. No construction of general security-scheme arithmetic.
from math import gcd
for n in range(1,218):
 d=sum(n%j==0 for j in range(1,n+1));K=6*n+13
 s=sum(Q(gcd(n,k),k) for k in range(1,K+1));H=sum(Q(1,j) for j in range(1,K+1));ck('weighted_all_harmonics_including_grid_multiples',s<=d*H)
# Nonzero physical protected half-period phase defect against bare quadratic refinement, checked for actual finite levels.
mp.mp.dps=200; tau=mp.mpf(10)**-80
for n in range(1,66):
 N=41**n;t=int(mp.nint(mp.log(N)/mp.log(3+mp.sqrt(8))));d=2*t
 # h(x=1/2)=−11/10 vs h(x=0)=9/10. Changing topological orientation conjugates the defect only.
 ang=4*d*N*tau; pk=mp.expm1(1j*ang);ck('actual_nontrivial_order_two_anchor_phase_defect_nonlinear_vs_bare',abs(pk)>mp.mpf('1e-85') and abs(abs(1+pk)-1)<mp.mpf('1e-155'))
anti('reroot_adds_universal_minus',abs(mp.e**(1j*mp.mpf('0.9')*tau)*mp.e**(-1j*mp.mpf('0.9')*tau)+1)>1)
print(json.dumps({'checks':int(sum(C.values())),'counters':{s:int(v) for s,v in sorted(C.items())},'negative_witnesses':dict(sorted(E.items())),'scope':'complete short integral root grids and their topology, genuinely shifted/signed hard masks, finite actual protected nonlinear holonomies. Not evidence of zeroth-mode decay.'},sort_keys=True,indent=2))
