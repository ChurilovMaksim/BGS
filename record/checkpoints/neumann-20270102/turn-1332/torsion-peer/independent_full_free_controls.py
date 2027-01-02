"""Independent b86 controls. The 1681-state FFT is the actual raw FM001 metaplectic comb; n=2,q=41 tests the physical torsion channels but lies OUTSIDE the paper's small-q graded-asymptotic region."""
from collections import Counter,defaultdict
from itertools import product,combinations
import math,json,random,numpy as np
from functools import lru_cache
from threadpoolctl import threadpool_limits
threadpool_limits(limits=1);rng=random.Random(631769); C=Counter(); neg=Counter()
def ck(s,b):
 if not b:raise ArithmeticError(s)
 C[s]+=1
def bad(s,b):
 if not b:raise ArithmeticError('surviving mutant '+s)
 neg[s]+=1
# Independent powers of actual T by multiplication in its quadratic coefficient algebra, not 2x2 matrix exponentiation.
def unit_power(h,N):
 x,y=1,0;a,b=3,2
 while h:
  if h%2:x,y=(x*a+2*y*b)%N,(x*b+y*a)%N
  a,b=(a*a+2*b*b)%N,2*a*b%N;h//=2
 return x,y
def vp(h):
 z=0
 while h%41==0:h//=41;z+=1
 return z
for n in [1,2,3,4,5,7,10,14,19]:
 N=41**n
 for h in [5*j*41**k+r*41**k for k in range(n) for j in (1,9) for r in range(5)]+[rng.randint(N,2*N) for _ in range(39)]:
  e=5//math.gcd(5,h);D=41**min(n,1+vp(h));q=N//D;a,b=unit_power(2*h*e,N)
  ck('independent_ring_primary_depth_and_order_calibration',math.gcd(a-1,b,N)==D and unit_power(2*h*e*q,N)==(1,0));
  for r in (1,2,3,4,5,10,40,41,82,205,410,1681):
   x,y=unit_power(2*h*r,N);d=math.gcd(x-1,y,N)
   ck('full_actual_harmonic_estimate_including_41_divisible_harmonics',d==(1 if r%e else 41**min(n,1+vp(r*h))) and d*q<=max(q,N*41**vp(r)))
   if e==5 and q==1 and r==5:bad('substitute_first_bare_harmonic_for_fifth',d==N and math.gcd(*(a0-t for a0,t in zip(unit_power(2*h,N),(1,0))),N)==1)
  if q**4<=N:
   ck('grade_directness_dimension_small_defect',5*q*q<N or N<=5)
   if n>=3:ck('cross_graph_differencing_shift_does_not_destroy_torsion_weights',q==1 or unit_power(5*41**(n-1-n//3),q)==(1,0))
# Direct optical FFT implementation of the actual 1681-state FM001 bare matrix and its torsion translation action. No chirp ansatz for b^e is used as input.
q=41;N=q*q;xx=np.arange(N,dtype=np.int64);aa=-pow(8,-1,N)%N;chirp=np.exp(2j*np.pi*((3*aa*xx*xx)%N)/N);ix=(-2*aa*xx)%N
r,s=np.indices((q,q));ei=lambda z:np.exp(2j*np.pi*(z%q)/q)
physical=lambda v:(np.fft.ifft(v,axis=1)*np.sqrt(q)).T.copy().reshape(-1)
zak=lambda v:np.fft.fft(v.reshape(q,q).T.copy(),axis=1)/np.sqrt(q)
def M(f):return chirp*np.fft.ifft(chirp*f)[ix]*np.sqrt(N)
def P(f,k):
 for _ in range(k):f=M(f)
 return f
def W(u,f):
 k,l=u;return np.exp(1j*np.pi*((2*(k%(2*N))*xx+(k*l)%(2*N))%(2*N))/N)*f[(xx+l)%N]
def err(a,b):return np.max(np.abs(a-b))
ones=np.ones((q,q));field=np.array([complex(rng.random(),rng.random()) for _ in range(N)]).reshape(q,q);v=physical(field)
ck('real_1681_state_fft_comb_is_unitary_and_zak_inverse',abs(np.linalg.norm(M(v))-np.linalg.norm(v))<1e-10 and err(zak(v),field)<5e-14)
# Sample the true symbol on 29x17 mesh, use exact support known from its degree. Independently form physical lag-summed K without copying channel weights.
X,Y=np.meshgrid(np.arange(29)/29,np.arange(17)/17,indexing='ij');a0=np.arccos(-.6)
R=lambda x:(1-np.cos(14*np.pi*x))*(1+np.cos(2*np.pi*x))
ham=np.cos(14*np.pi*X)+R(X)/10+R(X)*np.sin(2*np.pi*X)/100+R(X+.5)*np.cos(2*np.pi*Y-a0)/100-.1;fc=np.fft.fft2(ham)/(29*17)
cs={(k,l):fc[k%29,l%17] for k in range(-9,10) for l in range(-1,2) if abs(fc[k%29,l%17])>1e-9}; ck('independent_DFT_recovers_native_32_dictionary',len(cs)==32)
TT=lambda v:(3*v[0]+2*v[1],4*v[0]+3*v[1]);groups=[]
for u in cs:
 old=[]
 for G in groups:
  z=u;y=G[0]
  for _ in range(8):
   if z==G[0] or y==u:old.append(G);break
   z,y=TT(z),TT(y)
 if old:old[0].append(u)
 else:groups.append([u])
weights={G[0]:abs(sum(cs[u] for u in G))**2 for G in groups};V=sum(weights.values());ck('true_sum_orbit_translation_weights',abs(V-1650797/4000000)<2e-14)
for u in cs:
 ck('Egorov_in_1681_dimensions_actually_computed_from_FM001',err(M(W(u,v)),W(TT(u),M(v)))<2e-12)
 for uv in (u,TT(u),(-u[0],-u[1])):
  k,l=uv; test=ei(3*r+7*s)+.29*ei(2*r-s)
  # Direct theta from W f(A) W* on the true physical arrays, not from discrete difference in the proof.
  got=zak(W(uv,physical(test*zak(W((-k,-l),v)))))
  ck('literal_two_torsion_axes_sign_and_translation',err(got,field*np.roll(test,(-l,k),axis=(0,1)))<1e-12)
for h0 in (1,2,3,4,5,7,10,11):
 h=9*205+h0;e=1 if h%5==0 else 5;ph=zak(P(physical(ones),2*h0*e));ph/=ph[0,0];meas=zak(P(v,2*h0*e));cal=meas[0,0]/field[0,0]
 ck('direct_1681_state_bare_e_th_power_torsion_diagonal',err(meas/cal,ph*field)<7e-12 and err(abs(ph),ones)<2e-12)
 ck('true_nontrivial_torsion_fifth_or_first_gauss_magnitude',abs(abs(ph.mean())-1/q)<3e-13)
 if e==5:
  seed=np.zeros((q,q));seed[0,0]=1;bare0=zak(P(physical(seed),2*h0));bad('dropping_q_cutoff_to_q_square_eq_N_can_destroy_the_direct_grading',err(bare0,bare0[0,0]*seed)<2e-12 and abs(abs(bare0[0,0])-1)<2e-12)
 # Keep all independent dates along each true T orbit. Compare action on physical vector vs precomputed torus kernel.
 direct=np.zeros(N,complex);fast=np.zeros((q,q),complex)
 for orig,w in weights.items():
  u=orig
  for _ in range(5):
   k,l=u;direct+=w/5*W(u,physical(ph*zak(W((-k,-l),v))));fast+=w/5*np.roll(ph,(-l,k),axis=(0,1));u=TT(u)
 ck('full_native_K_channel_from_literal_raw_32_symbol_and_actual_base_operator',err(zak(direct),fast*field)<8e-12)
 bad('scalar_covariance_destroys_native_torsion_channel',err(fast,V*ph.mean()*ones)>1e-3)
# A structurally independent old/fresh-calendar Wick evaluation. For a finite noncommuting base C=M3 and a deliberately noncentral CP covariance, take X=I+u Y_old P. Compare every pair of fresh letters in E_C[X c_1 ... X c_r] via direct joint (two-colour) noncrossing matchings to the entire RHS of (2) at NONTRIVIAL old distributions.
l=3;I=np.eye(l,dtype=complex);D=np.diag(np.exp(2j*np.pi*np.arange(l)/l));Q0=np.roll(I,1,axis=0);eta=lambda b:.2*b+.4*(D.conj().T@b@D)+.4*(D@b@D.conj().T)
def joint(tokens):
 # token slots integer old/fresh or fixed base matrix; scalar vacuum with noncommutative matrix coefficients.
 if not tokens:return I
 if not isinstance(tokens[0],int):return tokens[0]@joint(tokens[1:])
 out=np.zeros_like(I);src=tokens[0]
 for j in range(1,len(tokens)):
  if isinstance(tokens[j],int) and tokens[j]==src:out+=eta(joint(tokens[1:j]))@joint(tokens[j+1:])
 return out
@lru_cache(None)
def cmasks(n):return [xx for i in range(n+1) if i%2==0 for xx in combinations(range(n),i)]
P0=.29*Q0+.11*D
# Stored old paths are built without using any fresh letter or invoking (2).
def m_old(seq):
 out=np.zeros_like(I)
 for mask in cmasks(len(seq)):
  tok=[]
  for n,a in enumerate(seq):
   if n in mask:tok.extend([0,P0]);
   tok.append(a)
  out+=joint(tok)
 return out
for steps in range(2,7):
 for trial in range(2):
  seq=[np.linalg.qr(np.array([complex(rng.random()-.5,rng.random()-.5) for t in range(9)]).reshape(3,3))[0] for j in range(steps)]
  for i,j in combinations(range(steps),2):
   got=np.zeros_like(I)
   for mask in cmasks(steps):
    tok=[]
    for n,a in enumerate(seq):
     if n in mask:tok.extend([0,P0]);
     if n==i or n==j:tok.append(1)
     tok.append(a)
    got+=joint(tok)
   factor=eta(seq[i]@m_old(seq[i+1:j]+[I]));rhs=m_old(seq[:i]+[factor@seq[j]]+seq[j+1:]);ck('every_pair_Ode2_vs_full_bicoloured_noncrossing_old_fresh_direct_evaluation',err(got,rhs)<8e-13)
   if err(got,m_old(seq[:i]+[np.trace(factor)/3*seq[j]]+seq[j+1:]))>1e-5:neg['incorrect_scalarization_of_internal_noncrossing_word']+=1
print(json.dumps(dict(total=sum(C.values()),counts=C,negative=neg,scope='real N=1681 raw comb and Zak spectrum, nontrivial-q K channels, distinct old/fresh Wick checks; finite evidence, not the analytic scaling theorem'),indent=2,sort_keys=True))
