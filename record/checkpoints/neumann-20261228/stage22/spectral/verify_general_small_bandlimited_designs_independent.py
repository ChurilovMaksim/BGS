#!/usr/bin/env python3
"""Independent general theta Weyl signs, exact arbitrary-cat character lifts and true finite cut products."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
from collections import Counter,defaultdict,deque
from functools import lru_cache
import random,itertools,math,json,cmath
import numpy as np
from scipy.linalg import expm
counts=Counter()
def ck(v,s):
    if not v:raise ArithmeticError(s)
    counts[s]+=1
rng=random.Random(2367021)
I=(1,0,0,1)
cats=((3,2,4,3),(5,2,2,1),(9,4,2,1),(1,-2,-2,5),(7,4,12,7))
def det(M):a,b,c,d=M;return a*d-b*c
def inv(M):
 a,b,c,d=M;q=det(M)
 return tuple(F(x,q) for x in (d,-b,-c,a))
def adj(M):a,b,c,d=M;return (d,-b,-c,a)
def tr(M):a,b,c,d=M;return (a,c,b,d)
def mm(X,Y):
 a,b,c,d=X;e,f,g,h=Y
 return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def mv(X,v):a,b,c,d=X;x,y=v;return a*x+b*y,c*x+d*y
def plus(v,w):return v[0]+w[0],v[1]+w[1]
def sub(v,w):return v[0]-w[0],v[1]-w[1]
def neg(v):return (-v[0],-v[1])
def scale(n,v):return n*v[0],n*v[1]
def wedge(v,w):return v[0]*w[1]-v[1]*w[0]
def dot(v,w):return v[0]*w[0]+v[1]*w[1]
def J(v):return (v[1],-v[0])
def mod(v):return tuple(x%1 for x in v)
def ct(v,N):return tuple((a+N//2)%N-N//2 for a in v)
def pwr(B,m):
 A=I
 while m:
  if m&1:A=mm(B,A)
  B=mm(B,B);m//=2
 return A
def pm(B,m,N):
 A=I
 while m:
  if m&1:A=tuple(x%N for x in mm(B,A))
  B=tuple(x%N for x in mm(B,B));m//=2
 return A
def fix(M):
 a,b,c,d=M;D=abs(det(M));v=((d%D,-c%D),(-b%D,a%D));S={(0,0)};q=deque(S)
 while q:
  a=q.popleft()
  for b in v:
   f=tuple(x%D for x in plus(a,b))
   if f not in S:S.add(f);q.append(f)
 ck(len(S)==D,'exact_general_complete_compatible_grid')
 return sorted((F(x,D),F(y,D)) for x,y in S)
def alias(v,h,N):return (-1)**((v[0]*h[1]+v[1]*h[0]+N*h[0]*h[1])%2)
# Exact parity covariance and non-theta counterguards, independent of prime factors.
for B in cats+((0,-1,1,4),(1,1,1,2),(2,1,1,1)):
 theta=(B[0]*B[2])%2==0 and (B[1]*B[3])%2==0
 ck(det(B)==1,'fixed_integer_cat_det')
 for N in (3,5,9,15,21,41):
  wrong=0
  for _ in range(60):
   v=(rng.randrange(-20,21),rng.randrange(-20,21));h=(rng.randrange(-8,9),rng.randrange(-8,9))
   same=alias(v,h,N)==alias(mv(B,v),mv(B,h),N)
   if theta:ck(same,'exact_ordinary_half_alias_scalar_covariance_general_theta')
   else:wrong+=not same
   if v!=(0,0):
    q=wedge(v,mv(B,v));ck(q!=0 and wedge(mv(B,v),mv(B,mv(B,v)))==q,'general_nonzero_integer_quadratic_eigenline_product_invariant')
  if not theta:ck(wrong>0,'negative_non_theta_ordinary_zero_characteristic_covariance_detected')
# Exact old bare cat scope: order 5·41^(n-1), odd-half signs and canonical spike lower.
B=cats[0]
for k in range(1,10):
 N=41**k;order=5*41**(k-1)
 ck(pm(B,order,N)==I and (k==1 or pm(B,order//41,N)!=I) and pm(B,order//5,N)!=I,'exact_bare_prime_power_order_lift')
 ck(pm(B,order,2*N)==I,'ordinary_half_sign_cancels_at_pure_cat_recurrence')
w=lambda t:16*max(F(0),1-4*abs(t-F(3,2)))**2
ck(sum(w(F(5*k,41)) for k in range(11,15))==F(35648,1681)>F(106,5),'pure_bare_scope_counterexample_canonical_energy_lower')

def e(t):return np.exp(2j*np.pi*float(t%1))
@lru_cache(maxsize=40000)
def W(N,a):
 k,c=a;i=np.arange(N);M=np.zeros((N,N),complex)
 # Reduce numerator modulo 2N before floating exponential to avoid large-lift drift.
 M[i,(i+c)%N]=np.exp(2j*np.pi*np.array([(k*(2*j+c))%(2*N) for j in i])/(2*N))
 return M
def trN(X):return np.trace(X)/len(X)
def basis(N):return list(itertools.product(range(-(N//2),N//2+1),repeat=2))
def bare(N,B):
 A=W(N,mv(B,(1,0)));C=W(N,mv(B,(0,1)))
 val,U=np.linalg.eig(A);j=np.argmin(abs(val-1));x=U[:,j];x/=np.linalg.norm(x)
 M=np.stack([np.linalg.matrix_power(C.conj().T,k)@x for k in range(N)],axis=1)
 ck(np.linalg.norm(M.conj().T@M-np.eye(N))<1e-10,'actual_general_finite_metaplectic_constructed_from_Weyl_pair')
 for a in basis(N):ck(np.linalg.norm(M@W(N,a)@M.conj().T-W(N,mv(B,a)))<2e-10,'exact_complete_ordinary_Weyl_metaplectic_covariance_on_composite_dimensions')
 return M
# Direct finite pure twisted scalar vs independent adjoint path decomposition and
# exact character annihilator on actual X_m; confirms ordinary deck sign even when N
# and |X_m| share divisors. Use moderate clocks.
for B in cats[:4]:
 for N in (3,5,9,15):
  M=bare(N,B);m=3 if max(abs(x) for x in B)<=5 else 2
  C=tuple(a-b for a,b in zip(pwr(B,m),I));X=fix(C);bm=np.linalg.matrix_power(M,m);vals=[]
  for theta in X:
   h=mv(C,theta);ck(all(x.denominator==1 for x in h),'compatible_integer_terminal_deck_general_cat')
   U=W(N,neg(tuple(map(int,h))))@bm;truth=abs(np.trace(U))**2;vals.append(truth)
   root=0j
   for v in basis(N):
    d=mv(C,v)
    if any(a%N for a in d):continue
    a=tuple(j//N for j in d);root+=alias(v,a,N)*e(-dot(theta,J(a)))
   ck(abs(root-truth)<1e-7*max(1,truth),'pure_actual_twisted_trace_vs_independent_integer_closed_phase')
  ck(abs(sum(vals)/len(vals)-1)<1e-8,'pure_cat_full_compatible_scalar_energy_exact_one')
  # Pure projective Weyl loop distribution on ordinary winding box; no prime needed.
  R=5*N+2;count=Counter(k%N for k in range(-R,R+1));L=2*R+1
  TV=sum(abs(F(count[a]*count[b],L*L)-F(1,N*N)) for a,b in itertools.product(range(N),repeat=2))
  ck(TV<=F(3*N,L),'pure_actual_homoclinic_full_box_depolarizing_residue_budget')

# General bandlimited nonzero physical Hermitian kick. Test actual signed finite
# Dyson products and Fourier extraction with a genuinely input-residue adaptive
# short stress order (some one, some two); this is NOT the asymptotic cutoff size.
coeff={(1,0):.013+.004j,(-1,0):.013-.004j,(0,1):-.006+.002j,(0,-1):-.006-.002j}
def cap(v):return 1+int((v[0]-v[1])%3==0)
def step_terms(N,B,v):
 u=mv(B,v);q={u:1+0j};result=[(u,1+0j)]
 for l in range(1,cap(ct(v,N))+1):
  p=defaultdict(complex)
  for a,c in q.items():
   for b,d in coeff.items():p[plus(a,b)]+=c*d*2*N*math.sin(math.pi*((wedge(b,a))%(2*N))/N)/l
  q=p
  result.extend((a,c) for a,c in q.items() if abs(c)>1e-16)
 return result
def path_coeffs(N,B,m,a,d):
 out=defaultdict(complex);wrong=defaultdict(complex);C=tuple(x-y for x,y in zip(pwr(B,m),I))
 for v in basis(N):
  q={v:1+0j}
  for j in range(m):
   z=defaultdict(complex)
   for u,c in q.items():
    for uu,p in step_terms(N,B,u):z[uu]+=p*c
   q=z
  for x,p in q.items():
   if abs(p)<1e-14:continue
   y=plus(sub(x,d),a);h=sub(y,v)
   if any(i%N for i in h):continue
   h=tuple(i//N for i in h)
   p*=e(F(-wedge(a,x)-wedge(plus(a,x),neg(d)),2*N))*alias(v,h,N)
   out[J(h)]+=p;wrong[neg(J(h))]+=p
 return out,wrong
def directed_cut(N,B,theta,m,M,a,d):
 V=np.array([W(N,v) for v in basis(N)]);n=N*N
 Q=np.eye(n,dtype=complex);x=theta
 for j in range(m):
  y=mv(B,x)
  A=sum(c*e(F(-dot(y,J(v)),N))*W(N,v) for v,c in coeff.items())
  ck(np.linalg.norm(A-A.conj().T)<1e-10,'actual_real_general_finite_Fourier_Hamiltonian_in_translated_chart')
  z=[]
  for v in basis(N):
   X=W(N,mv(B,v));S=X.copy();C=X.copy()
   for l in range(1,cap(v)+1):
    C=1j*N*(A@C-C@A)/l;S+=C
   z.append(np.einsum('aij,ij->a',V.conj(),S)/N)
  Q=np.stack(z,axis=1)@Q;x=y
 h=tuple(int(u) for u in sub(x,theta));D=W(N,neg(h))
 Ea=e(F(-dot(theta,J(a)),N))*W(N,a);Ed=e(F(-dot(theta,J(d)),N))*W(N,d)
 mark=np.stack([np.einsum('aij,ij->a',V.conj(),Ea@D@X@D.conj().T@Ed.conj().T)/N for X in V],axis=1)
 return np.trace(mark@Q)
wrongs=0
for B in cats[:3]:
 for N,m in ((3,2),(5,2)):
  M=bare(N,B);C=tuple(a-b for a,b in zip(pwr(B,m),I));X=fix(C);CT=tr(C);dt=det(CT);A=adj(CT)
  for a,d in (((0,0),(0,0)),((1,-1),(0,1))):
   pa,pw=path_coeffs(N,B,m,a,d);vals=[directed_cut(N,B,theta,m,M,a,d) for theta in X]
   marks=list(itertools.product(range(-3,4),repeat=2))+list(pa)[:6]
   for r in marks:
    def selected(k):return all(v%dt==0 for v in mv(A,sub(r,k)))
    exact=sum(p for k,p in pa.items() if selected(k));bad=sum(p for k,p in pw.items() if selected(k))
    observed=sum(v*e(dot(r,x)) for x,v in zip(X,vals))/len(X)
    ck(abs(observed-exact)<2e-8,'general_true_finite_marked_adaptive_cut_character_lift_agrees')
    wrongs+=int(abs(observed-bad)>1e-6)
ck(wrongs>5,'negative_wrong_J_Fourier_mark_sign_detected')

# Open Green exponent guard for arbitrary K>1, exact rational algebra.
for K in (F(1001,1000),F(11,10),F(3,2),F(2),F(7),F(100)):
 A=1-(K-1)/(4*K);left=(K-(K-1)/8)*A-(1+(K-1)/2)
 ck(left==(K-1)*(5*K-1)/(32*K)>0,'general_strict_open_Green_exponent_for_every_K_above_one')
print(json.dumps({'source_sha256':'85a094cc96f70af6550d2d2fc7c24843d784af36ba138527821b6deb5e91ae7f','checks':dict(sorted(counts.items())),'wrong_J_sign_rejected':wrongs,'pure_bare_canonical_scope_lower':'35648/1681','scope':'Independent exact ordinary-half theta signs across general cats/composite odd N; actual finite metaplectic and arbitrary nonzero real Fourier stress, direct adaptive cut vs integer-character path signs. Not an asymptotic stress inference or fixed-pin theorem.'},sort_keys=True))
