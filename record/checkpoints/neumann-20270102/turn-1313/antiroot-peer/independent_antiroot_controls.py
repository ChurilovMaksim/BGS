"""Independent anti-grid/cyclic chronology tests for 63ea. Uses the concrete FM001 metaplectic matrix, a separately reconstructed symbol and complete finite root grids. Bounded controls only."""
import numpy as np, math, itertools, json, hashlib, sympy as sp
from collections import Counter, defaultdict
from scipy.linalg import expm
from pathlib import Path
C=Counter(); neg=Counter()
asserted='63ea0e407dfc37e02f0ed1bbd5ba619baa9815e9b9617268f2f70640f5b4fb39'
# Source digest is recorded with peer proof; no external working-directory prerequisite for a portable replay.
def ck(s,v,n=1):
 if not v:raise ArithmeticError(s)
 C[s]+=n
def anti(s,v):
 if not v:raise ArithmeticError('missed mutant '+s)
 neg[s]+=1
# FM001 ordinary symbol via exact Laurent arithmetic.
z,w=sp.symbols('z w');i=sp.I;r=(1-(z**7+z**-7)/2)*(1+(z+z**-1)/2)
g=(z**7+z**-7)/2+r/10+r*(z-z**-1)/(200*i)+r.subs(z,-z)*(w*(-3-4*i)+(-3+4*i)/w)/1000-sp.Rational(1,10)
cs={}
for mon,cc in sp.Poly(sp.expand(g*z**10*w**2),z,w).terms():
 cs[(mon[0]-10,mon[1]-2)]=cc
ck('recover_32_actual_Hermitian_centered_coefficients',len(cs)==32 and (0,0) not in cs and all(sp.conjugate(cc)==cs[(-u[0],-u[1])] for u,cc in cs.items()));fc={u:complex(c) for u,c in cs.items()}
T=np.array([[3,2],[4,3]],dtype=object);I2=np.eye(2,dtype=object)
A2=lambda h:np.linalg.matrix_power(T,h)
adj=lambda B:np.array([[B[1,1],-B[0,1]],[-B[1,0],B[0,0]]],dtype=object)
det=lambda B:int(B[0,0]*B[1,1]-B[0,1]*B[1,0]); mat=lambda M,u:tuple(map(int,M@np.array(u,dtype=object)))
def equiv(u,v):return any(mat(A2(k),u)==v or mat(A2(k),v)==u for k in range(0,7))
groups=[]
for u in cs:
 for gr in groups:
  if equiv(u,gr[0]):gr.append(u);break
 else:groups.append([u])
V=sp.simplify(sum(abs(sum(cs[u] for u in G))**2 for G in groups));D0=sp.simplify(sum(cc*sp.conjugate(cc) for cc in cs.values()));D1=sp.Integer(0);lags=[]
for l in range(1,9):
 a0=sp.simplify(sum(cs.get(tuple(-k for k in mat(A2(l),u)),0)*cc for u,cc in cs.items()));lags.append(str(a0));D1+=2*a0
ck('exact_orbit_variance_two_independent_definitions',sp.simplify(D0+D1-V)==0 and V>0 and any(G==[(7,0)] for G in groups));anti('uncorrelated_samespecies_variance',V!=D0)
# Real modular metaplectic matrix with ordinary midpoint. Axes diagnosed by direct Egorov.
N=41; o=np.arange(N);xx,yy=np.meshgrid(o,o,indexing='ij'); inv8=pow(8,-1,N)
M=np.exp(2j*np.pi*((-inv8*(3*xx**2-2*xx*yy+3*yy**2))%N)/N)/math.sqrt(N)
def W(u):
 k,l=u;k%=2*N;l%=2*N;out=np.zeros((N,N),complex);out[o,(o+l)%N]=np.exp(1j*np.pi*((2*k*o+k*l)%(2*N))/N);return out
ck('direct_FM001_metaplectic_unitarity',np.linalg.norm(M@M.conj().T-np.eye(N))<1e-12)
for u in cs:
 ck('bare_Egorov_correct_integer_T_not_axis_swapped',np.linalg.norm(M@W(u)@M.conj().T-W(mat(T,u)))<1e-11)
Wmod=np.zeros((N,N),complex); Wmod[o,(o+1)%N]=np.exp(2j*np.pi*((o+pow(2,-1,N))%N)/N)
ck('explicit_odd_midpoint_gauge_for_mixed_harmonic',np.linalg.norm(Wmod+W((1,1)))<1.e-12); anti('unshifted_modular_Weyl_substitution',np.linalg.norm(Wmod-W((1,1)))>4)
for h in range(1,16):
 B0=np.linalg.matrix_power(M,2*h);dh=41 if h%5==0 else 1
 for k,l in itertools.product(range(N),repeat=2):
  # trace of B0 times row-shifted diagonal: W_{a,b} b=a+l
  ti=np.sum(B0[(o+l)%N,o]*np.exp(1j*np.pi*((2*k*o+k*l)%(2*N))/N));ck('full_direct_gauss_support_both_axes',abs(abs(ti)-(dh if k%dh==l%dh==0 else 0))<1e-10)
# Enumerate complete anti group using all generated lattice points over det denominators via BFS.
def grid(h,sg=1):
 B=A2(h)+sg*I2; Q=abs(det(B));Z=adj(B.T);gen=[tuple(int(zj)%Q for zj in col) for col in Z.T];seen={(0,0)};stack=[(0,0)]
 while stack:
  x=stack.pop()
  for y in gen:
   v=((x[0]+y[0])%Q,(x[1]+y[1])%Q)
   if v not in seen:seen.add(v);stack.append(v)
 ck('genuine_all_antiroot_grid' if sg==1 else 'separate_periodic_control_grid',len(seen)==Q);return Q,sorted(seen)
for h in range(1,6):
 Q,xs=grid(h);B=A2(h)+I2; Hpow=A2(h).T;Q2,ys=grid(h,-1)
 xp=np.array(xs,dtype=int)
 ck('N_divides_as_permutation_of_this_grid',set((N*x%Q,N*y%Q) for x,y in xs)==set(xs));ck('closing_shift_is_an_integer_N_lattice',all(sum(abs(int(zj)%Q) for zj in ((Hpow@Hpow-I2)@np.array(pp)))==0 for pp in xs))
 anti('positive_root_grid_has_different_order',Q!=Q2)
 for u in cs:
  loss=mat(A2(h),u); sm=np.exp(2j*np.pi*((xp@np.array(u)+xp@np.array(loss))%Q)/Q).mean();ck('true_antipodal_same_physical_character_not_equality',abs(sm-1)<1e-13)
  si=np.exp(2j*np.pi*((xp@np.array(u)-xp@np.array(loss))%Q)/Q).mean();sel=all(e%Q==0 for e in mat(adj(B),(u[0]-loss[0],u[1]-loss[1])));ck('exact_annihilator_from_direct_finite_character_sum',abs(si-int(sel))<1e-12)
  if not sel:neg['unflipped_second_half']+=1
# Direct finite physical-matrix interaction trace derivative with all x at h=2, fixed sample h=5 via direct Weyls.
# Direct roots enter with e(T^ju.x); E(0) uses its own bare matrix. The following independent second-order jet checks ordering, sign and cross trace.
for h in (2,5):
 q,xs=grid(h); B0=np.linalg.matrix_power(M,2*h); m=2*h; dh=41 if h%5==0 else 1;t0=.0002
 us=list(cs); cc=np.array([fc[u] for u in us]); word=[[mat(A2(j),u) for u in us] for j in range(m)];Wbank=np.array([[W(v) for v in VV] for VV in word]);Qi=np.array(word,dtype=float)
 jets=[];finite=[]
 for x0 in xs[::max(1,len(xs)//11)]:
  x=np.array(x0,dtype=float)/q; arr=cc[None,:]*np.exp(2j*np.pi*np.einsum('juk,k->ju',Qi,x));Aj=np.einsum('ju,juab->jab',arr,Wbank)
  ck('true_half_plus_conjugated_finite_matrix_generators_Hermitian',max(np.linalg.norm(mm-mm.conj().T) for mm in Aj)<2e-8)
  dif=np.zeros((N,N),complex);d2=np.zeros_like(dif)
  for a in Aj:d2-=a@a+2*a@dif;dif+=a
  p=np.trace(B0);p1=1j*np.trace(B0@dif);p2=np.trace(B0@d2);second=2*(abs(p1)**2+(p2*p.conjugate()).real)/(dh*dh)
  E=[]
  for ss in (-t0,0,t0):
   U=np.eye(N,dtype=complex)
   for A in Aj:U=expm(1j*ss*A)@U
   E.append(abs(np.trace(B0@U))**2/(dh*dh))
  fd=(E[0]-2*E[1]+E[2])/t0**2;ck('actual_ordered_matrix_squared_return_second_difference_with_bare_factor',abs(fd-second)<.0008)
  jets.append(second);finite.append(fd)
 ck('unheated_signed_matrix_not_independent_of_kick',max(map(abs,jets))>1.e-3)
# Exact arithmetic all-level canonical mass indexing independently from gcd of matrix.
for n in range(1,5):
 nn=41**n
 for h in list(range(1,800))+[5*41**i*j for i in range(6) for j in (1,2,40,41,42)]:
  # Work only in a finite residue ring using binary exponent; elementary matrix dimensions, no generic root algorithms.
  def pw(m):
   B=I2.copy();U=T.copy()
   while m:
    if m%2:B=(B@U)%nn
    U=(U@U)%nn;m//=2
   return B
  D=pw(h);dd=math.gcd(nn,*map(int,(D-I2).flatten()));dm=math.gcd(nn,*map(int,(pw(2*h)-I2).flatten()));s=min(n, (0 if h%5 else next((j+1 for j in range(n) if (h//5)%(41**(j+1))!=0),n)))
  ck('whole_canonical_all_level_bare_depth',dd==dm==41**s and math.gcd(det(D+I2),nn)==1)
  if dd>1:
   k=n-s;j=h//(5*41**(s-1));ck('correct_top_k_including_capped_tail',h*41**(k+1)==5*j*nn and (k==0 or j%41))
print(json.dumps({'checks':sum(C.values()),'counters':dict(sorted(C.items())),'negative_witnesses':dict(sorted(neg.items())),'exact_bare_GK_variance':str(V),'variance_without_lags':str(D0),'positive_lag_correlations':lags,'scope':'outside-author finite physical-matrix, full small anti-grid, exact harmonic/variance and arithmetic controls; no fixed-strength asymptotic or proof by numerics'},indent=2,sort_keys=True))
